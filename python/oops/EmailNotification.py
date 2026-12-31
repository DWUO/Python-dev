class Notification: 
  def __init__(self , recipient : str, message: str)-> None:

    if not isinstance(recipient,str) :
      raise TypeError("recipient must be non-empty string.")
    if not recipient.strip():
      raise ValueError("recipient cannot be empty.")
    if not isinstance(message,str):
      raise TypeError("message must be non-empty string.")
    if not message.strip():
      raise ValueError("message cannot be empty.")

    self.recipient : str = recipient.strip()
    self.message : str = message.strip()

  def format_payload(self)->str:
    return f"To {self.recipient}: {self.message}"

  
class RetryMixin:
  max_tries : int = 3

  def retry_info(self)-> str:
    return f"Max tries : {self.max_tries}"


class EmailNotification(RetryMixin , Notification):

  def __init__(self , recipient : str, message: str , subject : str) ->None:
    super().__init__(recipient, message)
    if not isinstance(subject,str) or not subject.strip():
      raise TypeError("subject must be non empty string.")


    self.subject : str = subject.strip().lower()


  def send_preview(self)->str:
    return f"[Email | {self.subject}] {self.format_payload()} ({self.retry_info()})"


if __name__ == "__main__":
  email1 = EmailNotification("Akshat" , "kaise ho sir" ,"justice")
  print(email1.send_preview())
  print([cls.__name__ for cls in EmailNotification.__mro__])

  # try:
  #   email3 = EmailNotification("Akshat", "hello", "   ")
  # except ValueError as err:
  #   print(f"Caught expected error: {err}")