
// control.ino - Semana 13
// Sensor HC-SR04 y recepcion de ordenes desde Python

const int TRIG = 9;
const int ECHO = 10;

// ======================================
// CONFIGURACION
// ======================================

void setup() {

  Serial.begin(115200);

  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);

  digitalWrite(TRIG, LOW);

}


// ======================================
// FUNCION PARA MEDIR DISTANCIA
// ======================================

float medirDistancia() {

  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);

  digitalWrite(TRIG, LOW);

  long tiempo = pulseIn(ECHO, HIGH, 30000);

  if (tiempo == 0) {
    return -1;
  }

  float distancia = tiempo * 0.0343 / 2;

  return distancia;
}


// ======================================
// FUNCION PARA RECIBIR ORDENES
// ======================================

void recibirOrden() {

  while (Serial.available() > 0) {

    char orden = Serial.read();

    switch (orden) {

      case 'A':
        Serial.println("CLASIFICACION: TAPADO");
        break;

      case 'B':
        Serial.println("CLASIFICACION: MAL_TAPADO");
        break;

      case 'C':
        Serial.println("CLASIFICACION: NO_TAPADO");
        break;

      case 'R':
        Serial.println("RECHAZO: ANOMALIA O BAJA CONFIANZA");
        break;

      case '0':
        Serial.println("SISTEMA EN REPOSO");
        break;

    }

  }

}


// ======================================
// BUCLE PRINCIPAL
// ======================================

void loop() {

  float distancia = medirDistancia();

  if (distancia > 0 && distancia <= 400) {
    Serial.println(distancia);
  }

  recibirOrden();

  delay(10);

}
