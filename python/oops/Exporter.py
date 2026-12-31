def _validate_items(items : list[str])-> None:
  """Shared validation helper so every exporter stays DRY."""
  if not isinstance(items, list):
    raise TypeError("items must be a list of strings.")
  if not all (isinstance (item , str) for item in items):
    raise TypeError("every element in items must be a string.")

class BaseExporter:

  def __init__(self , title : str)->None:
    if not isinstance(title,str):
      raise TypeError("title must be a string.")
    if not title.strip():
      raise ValueError("title must be a non empty string.")

    self.title : str = title.strip()


  def export(self , items : list[str])-> str:
    raise NotImplementedError("subClasses must implemet export().")

class CSVExporter(BaseExporter):
  def export(self, items :  list[str])-> str:
    _validate_items(items)
    return f"{self.title} :" + ",".join(items)


class BulletExporter(BaseExporter):
  def export(self, items: list[str])-> str:
    _validate_items(items)
    lines = "\n".join(f"- {item}" for item in items)
    return f"{self.title}\n{lines}"


class JSONLikeExporter:
  """unrelated class ( no BaseExporter parent) - works via Duck Typing."""

  def export(self , items : list[str])-> str:
    _validate_items(items)
    return f'{{{"items"} : {items}}}'


def run_export(exporter , items : list[str]) -> None:
  """Polymorphic function : never checks isinstance"""
  print(exporter.export(items))
  print("-"*20)


if __name__ =="__main__":
  data = ["Python" , "oop", "fastapi"]
  exporters = [
    CSVExporter("skils"),
    BulletExporter("skills"),
    JSONLikeExporter(),
  ]

  for exp in exporters:
    run_export(exp , data)

  try:
    run_export(CSVExporter("Bad"), [1, 2])
  except TypeError as err:
    print(f"Caught TypeError: {err}")

  try:
      BaseExporter("Test").export(["a"])
  except NotImplementedError as err:
      print(f"Caught NotImplementedError: {err}")