#include <Servo.h>

// --- KONFIGURASI PIN SERVO (PIN 8, 9, 10) ---
const int PIN_SERVO_PALANG_1 = 8;   // Servo 1 di Pin 8 (Palang Pintu 1)
const int PIN_SERVO_PALANG_2 = 9;   // Servo 2 di Pin 9 (Palang Pintu 2)
const int PIN_SERVO_JEMBATAN = 10;  // Servo 3 di Pin 10 (Pengangkat Jembatan)

// --- KONFIGURASI PIN
// SENSOR KAPAL & BUZZER ---
// (Ubah angka pin di bawah jika sensor/buzzer Anda dipasang di pin lain)
const int PIN_TRIG   = 2;           // Pin TRIG Sensor Ultrasonik Kapal
const int PIN_ECHO   = 3;           // Pin ECHO Sensor Ultrasonik Kapal
const int PIN_BUZZER = 4;           // Pin Positif (+) Buzzer

// --- PENGATURAN JARAK & SUDUT SERVO ---
const int BATAS_JARAK_KAPAL    = 7; // Jarak deteksi kapal (dalam cm)
const int SUDUT_PALANG_BUKA    = 90; // Sudut saat palang pintu terbuka
const int SUDUT_PALANG_TUTUP   = 0;  // Sudut saat palang pintu tertutup
const int SUDUT_JEMBATAN_TURUN = 0;  // Sudut saat jembatan turun/rata (normal)
const int SUDUT_JEMBATAN_NAIK  = 80; // Sudut saat jembatan terangkat

// --- MEMBUAT 3 OBJEK SERVO ---
Servo servoPalang1;
Servo servoPalang2;
Servo servoJembatan;

bool jembatanSedangTerangkat = false;

// Fungsi untuk membunyikan alarm Buzzer (beep-beep)
void bunyiAlarm(int jumlahBeep, int durasiMs) {
  for (int i = 0; i < jumlahBeep; i++) {
    digitalWrite(PIN_BUZZER, HIGH);
    delay(durasiMs);
    digitalWrite(PIN_BUZZER, LOW);
    delay(durasiMs);
  }
}

// Fungsi untuk membaca jarak kapal dari Sensor Ultrasonik (dalam cm)
long bacaJarakKapal() {
  digitalWrite(PIN_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PIN_TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PIN_TRIG, LOW);

  long durasi = pulseIn(PIN_ECHO, HIGH, 30000); // Timeout 30ms
  if (durasi == 0) {
    return 999; // Tidak ada kapal terdeteksi
  }
  return durasi * 0.034 / 2;
}

// Fungsi menggerakkan 2 servo palang pintu (Pin 8 & Pin 9) bersamaan sambil bunyi buzzer
void gerakDuaPalang(int sudutAwal, int sudutTujuan, int jedaMs) {
  if (sudutAwal < sudutTujuan) {
    for (int pos = sudutAwal; pos <= sudutTujuan; pos++) {
      servoPalang1.write(pos);
      servoPalang2.write(pos);
      // Buzzer berbunyi putus-putus selama palang bergerak
      digitalWrite(PIN_BUZZER, (pos / 15) % 2 == 0 ? HIGH : LOW);
      delay(jedaMs);
    }
  } else {
    for (int pos = sudutAwal; pos >= sudutTujuan; pos--) {
      servoPalang1.write(pos);
      servoPalang2.write(pos);
      digitalWrite(PIN_BUZZER, (pos / 15) % 2 == 0 ? HIGH : LOW);
      delay(jedaMs);
    }
  }
  digitalWrite(PIN_BUZZER, LOW);
}

// Fungsi menggerakkan servo jembatan (Pin 10) secara halus sambil bunyi buzzer
void gerakJembatan(int sudutAwal, int sudutTujuan, int jedaMs) {
  if (sudutAwal < sudutTujuan) {
    for (int pos = sudutAwal; pos <= sudutTujuan; pos++) {
      servoJembatan.write(pos);
      digitalWrite(PIN_BUZZER, (pos / 15) % 2 == 0 ? HIGH : LOW);
      delay(jedaMs);
    }
  } else {
    for (int pos = sudutAwal; pos >= sudutTujuan; pos--) {
      servoJembatan.write(pos);
      digitalWrite(PIN_BUZZER, (pos / 15) % 2 == 0 ? HIGH : LOW);
      delay(jedaMs);
    }
  }
  digitalWrite(PIN_BUZZER, LOW);
}

void setup() {
  Serial.begin(9600);
  Serial.println("=== Sistem Jembatan Otomatis (Servo Pin 8,9,10 + Sensor + Buzzer) ===");

  // Mengatur mode pin Sensor & Buzzer
  pinMode(PIN_TRIG, OUTPUT);
  pinMode(PIN_ECHO, INPUT);
  pinMode(PIN_BUZZER, OUTPUT);
  digitalWrite(PIN_BUZZER, LOW);

  // Menghubungkan 3 motor servo ke Pin 8, 9, dan 10
  servoPalang1.attach(PIN_SERVO_PALANG_1);
  servoPalang2.attach(PIN_SERVO_PALANG_2);
  servoJembatan.attach(PIN_SERVO_JEMBATAN);

  // Posisi Awal: Jembatan turun (0 derajat), Kedua Palang Terbuka (90 derajat)
  servoJembatan.write(SUDUT_JEMBATAN_TURUN);
  servoPalang1.write(SUDUT_PALANG_BUKA);
  servoPalang2.write(SUDUT_PALANG_BUKA);

  // Bunyi beep 1x tanda sistem siap
  bunyiAlarm(1, 150);
  delay(1000);
}

void loop() {
  long jarak = bacaJarakKapal();

  Serial.print("Jarak Kapal: ");
  Serial.print(jarak);
  Serial.println(" cm");

  // 1. JIKA KAPAL TERDETEKSI (Jarak <= 15 cm) DAN JEMBATAN MASIH TURUN
  if (jarak <= BATAS_JARAK_KAPAL && !jembatanSedangTerangkat) {
    Serial.println("[!] Kapal terdeteksi! Membunyikan alarm & menutup palang...");

    // Bunyikan alarm peringatan 3 kali sebelum palang menutup
    bunyiAlarm(3, 200);

    // Langkah 1: Tutup Palang Pintu 1 (Pin 8) & Palang Pintu 2 (Pin 9)
    gerakDuaPalang(SUDUT_PALANG_BUKA, SUDUT_PALANG_TUTUP, 15);
    delay(1000); // Tunggu 1 detik setelah palang tertutup

    // Langkah 2: Angkat Jembatan (Pin 10) secara perlahan
    Serial.println("[!] Mengangkat jembatan...");
    gerakJembatan(SUDUT_JEMBATAN_TURUN, SUDUT_JEMBATAN_NAIK, 25);

    jembatanSedangTerangkat = true;
    Serial.println("[OK] Jembatan terangkat. Kapal silakan lewat.");
  }

  // Selama jembatan sedang terangkat (kapal masih lewat), bunyikan beep singkat
  else if (jarak <= BATAS_JARAK_KAPAL && jembatanSedangTerangkat) {
    bunyiAlarm(1, 100);
  }

  // 2. JIKA KAPAL SUDAH LEWAT (Jarak > 15 cm) DAN JEMBATAN MASIH TERANGKAT
  else if (jarak > BATAS_JARAK_KAPAL && jembatanSedangTerangkat) {
    delay(2000); // Tunggu 2 detik memastikan kapal benar-benar sudah lewat

    // Cek ulang sensor sekali lagi demi keamanan
    if (bacaJarakKapal() > BATAS_JARAK_KAPAL) {
      Serial.println("[!] Kapal sudah lewat. Menurunkan jembatan...");
      bunyiAlarm(2, 150);

      // Langkah 1: Turunkan Jembatan (Pin 10) secara perlahan
      gerakJembatan(SUDUT_JEMBATAN_NAIK, SUDUT_JEMBATAN_TURUN, 25);
      delay(1000); // Tunggu 1 detik setelah jembatan rapat

      // Langkah 2: Buka kembali Palang Pintu 1 (Pin 8) & Palang Pintu 2 (Pin 9)
      Serial.println("[!] Membuka kedua palang pintu jalan...");
      gerakDuaPalang(SUDUT_PALANG_TUTUP, SUDUT_PALANG_BUKA, 15);

      digitalWrite(PIN_BUZZER, LOW); // Pastikan buzzer mati saat kondisi normal
      jembatanSedangTerangkat = false;
      Serial.println("[OK] Jembatan normal kembali. Kendaraan boleh melintas.");
    }
  }

  delay(200);
}