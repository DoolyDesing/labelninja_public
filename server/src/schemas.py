from pydantic import BaseModel
# ----- Схемы для этикеток -----
class StylesSchema(BaseModel):
    fontSize: int
    bold: bool
    align: str
    uppercase: bool
    
class LabelSchema(BaseModel):
	size: tuple[int, int] = (58, 40)
	topic: str
	extra_info: list[str]
	barcode: str
	styles: StylesSchema
	# "styles": {
	# 	 "fontSize": int,
	# 	 "bold": bool,
	# 	 "align": str,
	# 	 "uppercase": bool