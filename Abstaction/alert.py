from abc import ABC, abstractmethod

class Alert(ABC):

    @abstractmethod
    def send_alert(self, message):
        pass


class SMSAlert(Alert):
    def send_alert(self, message):
        print("SMS Alert: ", message)

class EmailAlert(Alert):
    def send_alert(self, message):
        print("Email Alert: ", message)

class AlarmAlert(Alert):
    def send_alert(self, message):
        print("Hospital Alert: ", message)

alertsv = [
    SMSAlert(), 
    EmailAlert(), 
    AlarmAlert()
]

for alert in alertsv:
    alert.send_alert("Emergency situation")