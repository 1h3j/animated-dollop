import serial
import time
import requests
from django.core.management.base import BaseCommand
from logger_app.models import RFIDTag, Webhook, LogEntry

class Command(BaseCommand):
    help = 'Listen to Arduino COM port and log messages'

    def add_arguments(self, parser):
        parser.add_argument('--port', type=str, default='COM3', help='COM port (e.g., COM3 or /dev/ttyUSB0)')

    def handle(self, *args, **options):
        port = options['port']
        try:
            ser = serial.Serial(port, 9600, timeout=1)  # Adjust baud rate if needed
            self.stdout.write(f"Listening on {port}...")
        except serial.SerialException as e:
            self.stderr.write(f"Error opening serial port: {e}")
            return

        while True:
            try:
                line = ser.readline().decode('utf-8').strip()
                # check if it's in the RFID rows?
                if line:
                    self.stdout.write(f"Received: {line}")
                    # Create log entry
                    log_entry = LogEntry.objects.create(message=line)
                    
                    # Check if it's an RFID tag (contains ':')
                    if ':' in line:
                        try:
                            tag = RFIDTag.objects.get(tag_id=line)
                            log_entry.tag = tag
                            log_entry.save()
                            # Send to Discord
                            webhook = Webhook.objects.first()

                            ser.write(b"GRANTED")
                            if webhook:
                                payload = {"content": f"RFID Tag Detected: {tag.name} (Tag: {tag.tag_id})"}
                                requests.post(webhook.url, json=payload)
                                log_entry.webhook_used = webhook
                                log_entry.save()
                        except RFIDTag.DoesNotExist:
                            self.stdout.write(f"Unknown tag: {line}")
                            ser.write(b"DENIED")
                    else:
                        # Just log the message
                        pass
            except KeyboardInterrupt:
                self.stdout.write("Stopping listener...")
                break
            except Exception as e:
                self.stderr.write(f"Error: {e}")
            time.sleep(0.1)  # Small delay to avoid busy waiting
