import json
import sys
import time
import requests
import serial
from serial.tools import list_ports

API_URL = "https://sem5-jipp.netlify.app/api/scores"
API_KEY = "TUTAJ_WKLEJ_SWOJE_HASLO_Z_NETLIFY"
SERIAL_PORT = None
BAUD_RATE = 115200


def find_microbit_port():
    ports = list_ports.comports()
    for port in ports:
        dev = (port.device or "").lower()
        desc = (port.description or "").lower()
        hwid = (port.hwid or "").lower()
        if (
            "mbed" in desc
            or "micro:bit" in desc
            or "usb serial device" in desc
            or "0d28" in hwid
            or "usbmodem" in dev
        ):
            return port.device
    for port in ports:
        if "bluetooth" not in (port.device or "").lower():
            return port.device
    return None


def send_score_to_api(packet_id, player_id, score):
    payload = {
        "player_id": player_id,
        "score": score,
        "packet_id": packet_id,
    }
    headers = {
        "Content-Type": "application/json",
        "x-api-key": API_KEY,
    }
    try:
        resp = requests.post(API_URL, headers=headers, data=json.dumps(payload), timeout=10)
        if resp.status_code in (200, 201):
            print(f"[OK] Zapisano: {player_id} -> {score} (pkt={packet_id})")
            return True
        print(f"[BLAD API] Status {resp.status_code}: {resp.text}")
        return False
    except requests.RequestException as exc:
        print(f"[BLAD SIECI] {exc}")
        return False


def process_line(line):
    parts = line.split(";")
    if len(parts) == 4 and parts[0] == "S":
        _, packet_id, player_id, score_str = parts
        packet_id = packet_id.strip()
        player_id = player_id.strip().upper()
        try:
            score = int(score_str.strip())
        except ValueError:
            print(f"[IGNOROWANO] Niepoprawny wynik: {score_str}")
            return None

        if send_score_to_api(packet_id, player_id, score):
            return f"ACK;{packet_id}\n"
    else:
        print(f"[INFO] Pominieto linie: {line}")
    return None


def run_test_mode():
    print("=== TRYB TESTOWY (bez micro:bita) ===")
    print("Wpisz pakiet w formacie: S;<packet_id>;<player_id>;<score>")
    print("Przyklad: S;101;KAC;15   (wpisz 'q' aby wyjsc)\n")
    while True:
        try:
            line = input("Symulacja USB > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nZatrzymano tryb testowy.")
            break
        if line.lower() == "q":
            break
        if not line:
            continue
        ack = process_line(line)
        if ack:
            print(f"[SYMULACJA USB -> micro:bit] Odeslano: {ack.strip()}")


def main():
    if not API_KEY or API_KEY == "TUTAJ_WKLEJ_SWOJE_HASLO_Z_NETLIFY":
        print("Uzupelnij najpierw API_KEY w skrypcie!")
        return

    if "--test" in sys.argv:
        run_test_mode()
        return

    port_name = SERIAL_PORT or find_microbit_port()
    if not port_name:
        print("Nie wykryto portu USB. Podlacz micro:bita lub uruchom: python bramka_pc.py --test")
        return

    print(f"Laczenie z portem {port_name} ({BAUD_RATE} baud)...")
    while True:
        try:
            with serial.Serial(port_name, BAUD_RATE, timeout=1) as ser:
                print("Bramka aktywna. Oczekiwanie na wyniki z micro:bita...")
                while True:
                    raw = ser.readline()
                    if not raw:
                        continue
                    line = raw.decode("utf-8", errors="ignore").strip()
                    if not line:
                        continue
                    print(f"[USB] Odebrano: {line}")
                    ack = process_line(line)
                    if ack:
                        ser.write(ack.encode("utf-8"))
        except serial.SerialException as exc:
            print(f"[PORT USB] {exc}. Ponawiam za 2 s...")
            time.sleep(2)
        except KeyboardInterrupt:
            print("\nZatrzymano bramke.")
            break


if __name__ == "__main__":
    main()
