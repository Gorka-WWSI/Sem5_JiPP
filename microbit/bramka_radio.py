RADIO_GROUP = 42

radio.set_group(RADIO_GROUP)
radio.set_transmit_power(7)
serial.redirect_to_usb()

def on_received_string(receivedString):
    # Oczekiwany format: S;<packet_id>;<player_id>;<score>
    parts = receivedString.split(";")
    if len(parts) == 4 and parts[0] == "S":
        packet_id = parts[1]
        # Przekaż wynik po USB do skryptu na komputerze prowadzącego
        serial.write_line(receivedString)
        # Odeślij potwierdzenie do konsoli gracza
        radio.send_string("ACK;" + packet_id)
        basic.show_icon(IconNames.YES)
        basic.pause(300)
        basic.show_icon(IconNames.DIAMOND)

radio.on_received_string(on_received_string)
basic.show_icon(IconNames.DIAMOND)