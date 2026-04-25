from fpdf import FPDF
from io import BytesIO
from barcode import Code128
from barcode.writer import SVGWriter

from schemas import LabelSchema

  # "topic": "topic",
  # "extra_info": [],
  # "barcode": "barcode",
  # "styles": {
  #     "fontSize": 13,
  #     "bold": false,
  #     "align": "left",
  #     "uppercase": false
  # }

def render(size: tuple[int, int] = (58, 40), data: LabelSchema = None):
  if data is None:
    data = {
        "topic": "Наименование",
        "extra_info": [],
        "barcode": "123456789",
        "styles": {
            "fontSize": 13,
            "bold": False,
            "align": "left",
            "uppercase": False
        }
    }

  #-----  КОНСТАНТЫ -----
  # TOPIC_TEXT = data['topic']
  # EXTRA_INFO = data['extra_info']
  # BARCODE = data['barcode']
  
  # INFO_FONT_SIZE = data['styles']['fontSize'] * 0.5
  # BOLD = data['styles']['bold']
  # INFO_ALIGN = data['styles']['align'][0].upper()
  # UPPERCASE = data['styles']['uppercase']

  # fontSize: int
  # bold: bool
  # align: str
  # uppercase: bool

  TOPIC_TEXT = data.topic
  EXTRA_INFO = data.extra_info
  BARCODE = data.barcode
  STYLES = data.styles
  INFO_FONT_SIZE = STYLES.fontSize * 0.5
  BOLD = STYLES.bold
  INFO_ALIGN = STYLES.align[0].upper()
  UPPERCASE = STYLES.uppercase
  


  pdf = FPDF(format=size)
  pdf.set_auto_page_break(auto=False)
  pdf.set_margins(3.2, 1.65, 3.2)
  pdf.b_margin = 1.78
  MARGIN_BLOCK = 2.12

  pdf.add_page()

  #-----  Регистрация шрифтов -----
  pdf.add_font('arial', '', './src/labels/factory/fonts/arial.ttf')
  pdf.add_font('arial', 'B', './src/labels/factory/fonts/arial_bold.ttf')



  #-----  Наименование  -----
  TOPIC_FONT_SIZE = 13
  pdf.set_font('arial', 'B' if BOLD else '', TOPIC_FONT_SIZE)
  TOPIC_HEIGHT = pdf.font_size
  pdf.cell(pdf.w - pdf.l_margin - pdf.r_margin, TOPIC_HEIGHT, TOPIC_TEXT, align='C')


  #----- ИНФОРМАЦИЯ -----
  pdf.set_font('arial', '', INFO_FONT_SIZE)
  INFO_FONT_HEIGHT = pdf.font_size
  INFO_MARGIN_TOP = MARGIN_BLOCK + TOPIC_HEIGHT

  pdf.set_y(pdf.get_y() + INFO_MARGIN_TOP)
  info_y_top = pdf.get_y()
  INFO_TEXT = "\n".join(EXTRA_INFO)
  pdf.multi_cell(pdf.w - pdf.l_margin - pdf.r_margin, INFO_FONT_HEIGHT, INFO_TEXT.upper() if UPPERCASE else INFO_TEXT, align=INFO_ALIGN)
  info_y_bottom = pdf.get_y()

  

  #----- БАРКОД -----
  BARCODE_FONT_SIZE = 12
  pdf.set_font('arial', '', BARCODE_FONT_SIZE)
  BARCODE_FONT_HEIGHT = pdf.font_size
  barcode_number_y = pdf.h - pdf.b_margin - pdf.font_size

  pdf.set_xy(pdf.l_margin, pdf.h - pdf.b_margin - BARCODE_FONT_HEIGHT)
  pdf.cell(pdf.w - pdf.l_margin - pdf.r_margin, BARCODE_FONT_HEIGHT, BARCODE, align='C')




  #----- ШТРИХ-КОД -----
  barcode_y_top = info_y_bottom + MARGIN_BLOCK
  barcode_y_bottom = barcode_number_y
  BARCODE_HEIGHT = barcode_y_bottom - barcode_y_top

  buffer = BytesIO()
  Code128(BARCODE, writer=SVGWriter()).write(buffer, options={
    "module_width": 0.25,   # 0.23–0.35 мм подбирай под сканер
    "module_height": 100.0,  # высота штрихов
    "quiet_zone": 2.5,      # поля слева/справа
    "write_text": False,     # подпись под кодом
    "font_size": 0,
    "text_distance": 0,
  })
  buffer.seek(0)
  pdf.image(buffer, x=0, y=pdf.h-pdf.b_margin-BARCODE_HEIGHT-BARCODE_FONT_HEIGHT, w=pdf.w, h=BARCODE_HEIGHT)
  return pdf.output(dest="S")
