def _validate_message(message: str)-> None :
  if not isinstance(message,str):
    raise TypeError("message must be a string.")
  if not message.strip():
    raise ValueError("message must be non empty string.")

class BaseNotifier:

  def __init__(self, sender: str ) ->None:
    if not isinstance(sender,str):
      raise TypeError("sender must be a string.")
    if not sender.strip():
      raise ValueError("sender ust be on empty string.")

    self.sender : str = sender.strip()

  def send(self , message: str ) -> str  :
    raise NotImplementedError("Subclasses must implement send().")


class EmailNotifier(BaseNotifier):
  def send(self, message : str):
    _validate_message(message)
    return f"[EMAIL from {self.sender}] {message}"

  
class SMSNotifier(BaseNotifier):
  def send(self, message : str):
    _validate_message(message)
    return f"[SMS from {self.sender}] {message}"

class ConsoleNotifier:
  def send(self,message : str) ->str:
    _validate_message(message) 
    return f"[CONSOLE] {message}"

def broadcast(notifier: list , message : str) -> None :
  print(notifier.send(message))
  print("-"*40)

if __name__ == "__main__":
  data = "Hi sir" 
  noti =[
    EmailNotifier("AKshat"),
    SMSNotifier("Bhakti"),
    ConsoleNotifier(),
  ]

  for notifier in noti :
    broadcast(notifier ,data)

  try :
    broadcast(EmailNotifier("Akshat"),(" "))
  except (TypeError , ValueError) as err:
    print(f"Caught error : {err}")
  try :
    BaseNotifier("Akshat").send("hi")
  except NotImplementedError as err:
    print(f"Caught error : {err}")