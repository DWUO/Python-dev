class ServerConfig:

  def __init__(self,host:str,port:int , use_ssl:bool = True) -> None:
    if not isinstance(host,str):
      raise TypeError("host must be a string.")
    if not host.strip():
      raise ValueError("Host must be non-empty string")

    if isinstance(port,bool) or not isinstance(port,int):
      raise TypeError("port must be an integer")
    if port < 1 or port > 65535:
      raise ValueError("port must be lie between 1 and 65535.")

    if not isinstance(use_ssl,bool):
      raise TypeError("use _ssl must be a boolean value only")

    self.host:str = host.strip().lower()
    self.port:int = port
    self.use_ssl:bool = use_ssl
    protocol = "https" if self.use_ssl else "http"
    self.base_url:str = f"{protocol}://{self.host}:{self.port}"


if __name__ == "__main__":
  prod = ServerConfig("api.myapp.com", 443)
  local = ServerConfig("localhost", 8000, use_ssl=False)
  print(prod.base_url)
  print(local.base_url)

  try:
    bad_port = ServerConfig("local host" , True)
  except (TypeError,ValueError) as err:
    print(f"caugh unexpected error : {err}")