from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "output"
OUT.mkdir(parents=True, exist_ok=True)
OLIVE, LIGHT, BEIGE = "384525", "B3B578", "F0EDDB"

sections = [
    ("1 INTRODUÇÃO", "A Estufa Inteligente é um projeto de Internet das Coisas (IoT) voltado ao monitoramento e à automação de um ambiente de cultivo. A solução combina sensores, atuadores, conectividade e uma interface de acompanhamento para apoiar decisões de irrigação e ventilação. O projeto adota o ESP32 como unidade de controle e o PlatformIO como ambiente de desenvolvimento.", ["O escopo desta documentação é técnico e acadêmico. O circuito físico, as integrações com MQTT, o back-end e o banco de dados são apresentados como arquitetura e plano de implementação; a base inicial do firmware já está organizada no repositório." ]),
    ("2 JUSTIFICATIVA", "O cultivo em pequena escala depende de observações frequentes e pode sofrer com excesso ou falta de água, temperaturas elevadas e baixa luminosidade. A automação permite coletar dados em intervalos regulares, aplicar regras simples e disponibilizar informações para consulta local. Além de reduzir desperdícios, a proposta favorece a aprendizagem integrada de eletrônica, programação, redes e engenharia de software.", ["A identidade visual utiliza verde-oliva (#384525), verde-claro (#B3B578) e bege (#F0EDDB), associando tecnologia, cultivo e sustentabilidade." ]),
    ("3 OBJETIVOS", "Objetivo geral: projetar uma plataforma IoT para monitorar variáveis ambientais e acionar dispositivos de uma estufa de pequeno porte.", ["Objetivos específicos: medir temperatura, umidade do ar, umidade do solo e luminosidade; controlar bomba e ventilador; disponibilizar dashboard responsivo; estruturar comunicação MQTT; registrar histórico; documentar testes, segurança e implantação." ]),
    ("4 REQUISITOS", "Requisitos funcionais: RF01 ler sensores em intervalos configuráveis; RF02 converter leituras para unidades compreensíveis; RF03 acionar a bomba quando o solo estiver seco; RF04 acionar o ventilador acima do limite térmico; RF05 permitir modo automático e manual; RF06 exibir estado no dashboard; RF07 publicar telemetria via MQTT; RF08 registrar histórico em banco de dados.", ["Requisitos não funcionais: RNF01 interface responsiva; RNF02 atualização periódica; RNF03 credenciais fora do código versionado; RNF04 operação segura após perda de rede; RNF05 código modular; RNF06 documentação reproduzível; RNF07 possibilidade de simulação no Wokwi." ]),
    ("5 COMPONENTES E GPIOs", "O protótipo considera um ESP32 DevKit v1, um sensor DHT22, um sensor capacitivo de umidade do solo, um LDR e dois módulos de relé. A alimentação de cargas deve ser isolada e dimensionada de acordo com bomba e ventilador reais.", ["A tabela abaixo é uma referência de projeto e deve ser conferida durante a montagem física."]),
    ("6 ARQUITETURA", "A arquitetura é dividida em quatro camadas: aquisição, controle, comunicação e apresentação. A camada de aquisição lê os sensores; a camada de controle aplica as regras; a comunicação oferece HTTP local e MQTT; a apresentação exibe indicadores, estados e alertas.", ["Fluxo principal: sensores → ESP32 → regras automáticas → relés. Em paralelo: ESP32 → MQTT → back-end → banco de dados → dashboard web." ]),
    ("7 DESENVOLVIMENTO", "O desenvolvimento recomendado utiliza VS Code com a extensão PlatformIO IDE. O arquivo platformio.ini define a placa, o framework Arduino, a velocidade do monitor serial e as bibliotecas. O firmware atual está em src/main.cpp e contém dashboard HTTP embutido, modo automático e Access Point de contingência.", ["Comandos: pio project init; pio run; pio run -t upload; pio device monitor. As credenciais Wi-Fi devem ser configuradas antes do uso." ]),
    ("8 SIMULAÇÃO", "O Wokwi pode ser utilizado para validar a lógica antes da montagem. A simulação deve representar o ESP32, o DHT22, entradas analógicas e LEDs ou relés como substitutos dos atuadores. Como os componentes físicos e os modelos simulados podem ter comportamentos diferentes, a calibração final deve ocorrer no hardware.", ["Plataformas alternativas incluem Tinkercad para circuitos simples, simuladores de microcontroladores compatíveis com Arduino e testes locais da API usando navegador ou Postman." ]),
    ("9 MQTT, BACK-END E BANCO", "A integração MQTT deve usar tópicos separados por dispositivo e tipo de dado, por exemplo estufa/telemetria e estufa/comandos. Recomenda-se payload JSON com timestamp, temperatura, umidade, solo, luz, bomba e ventilador. Um serviço back-end pode assinar telemetria, validar mensagens e persistir os registros em banco relacional ou serviço gerenciado.", ["A comunicação deve prever autenticação, TLS quando disponível, limites de frequência, reconexão e retenção controlada. O dashboard não deve acessar diretamente credenciais do broker ou do banco." ]),
    ("10 FRONT-END E IDENTIDADE VISUAL", "O protótipo visual adota cartões de indicadores, navegação lateral, status de dispositivos, alertas e gráficos de tendência. A paleta oficial é aplicada em estados de ação e destaque, mantendo o bege como fundo de apoio e o verde-oliva para títulos e navegação.", ["Indicadores recomendados: temperatura, umidade do ar, umidade do solo, luminosidade, estado da bomba, estado do ventilador, conectividade e última atualização." ]),
    ("11 SEGURANÇA E SUSTENTABILIDADE", "As credenciais devem permanecer fora do repositório. O firmware deve iniciar com atuadores desligados, evitar acionamentos repetidos e apresentar estado seguro em falhas de sensor. Para cargas de maior potência, devem ser observados isolamento, fusíveis, aterramento e orientação técnica.", ["Indicadores ambientais sugeridos: volume estimado de água utilizado, tempo de acionamento da bomba, disponibilidade do sistema, redução de regas manuais e percentual de leituras dentro da faixa definida." ]),
    ("12 TESTES E CRONOGRAMA", "Os testes devem cobrir leitura de sensores, conversão de valores, regras de acionamento, perda de Wi-Fi, modo manual, API, MQTT e visualização. Cada teste deve registrar pré-condição, procedimento, resultado esperado e evidência.", ["Cronograma sugerido: semana 1 requisitos e circuito; semana 2 firmware e simulação; semana 3 dashboard e API; semana 4 MQTT e banco; semana 5 testes integrados; semana 6 documentação e publicação." ]),
    ("13 PUBLICAÇÃO E REFERÊNCIAS", "O projeto deve ser publicado no GitHub com README, licença, diagrama, instruções de montagem, arquivo platformio.ini, código-fonte e exemplos de configuração. Segredos e arquivos de build devem permanecer ignorados pelo Git.", ["Referências técnicas: documentação do ESP32 e do Arduino; documentação do PlatformIO; documentação do MQTT; documentação do Wokwi; normas ABNT aplicáveis ao trabalho acadêmico e à apresentação de referências." ]),
]

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), color); tcPr.append(shd)

def setup_doc(doc):
    sec = doc.sections[0]; sec.page_width = Inches(8.27); sec.page_height = Inches(11.69)
    sec.top_margin = Inches(.9); sec.bottom_margin = Inches(.8); sec.left_margin = Inches(1.2); sec.right_margin = Inches(.8)
    for style_name in ['Normal','Body Text','Title','Heading 1','Heading 2']:
        style = doc.styles[style_name]; style.font.name='Times New Roman'; style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    doc.styles['Normal'].font.size=Pt(12); doc.styles['Normal'].paragraph_format.line_spacing=1.5; doc.styles['Normal'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    for name, size in [('Title',20),('Heading 1',15),('Heading 2',13)]: doc.styles[name].font.size=Pt(size); doc.styles[name].font.bold=True; doc.styles[name].font.color.rgb=RGBColor.from_string(OLIVE)

def add_footer(section):
    p=section.footer.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('Estufa Inteligente | Documentação técnica'); r.font.name='Times New Roman'; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(OLIVE)

def build_docx():
    doc=Document(); setup_doc(doc); add_footer(doc.sections[0])
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('\n\n\nESTUFA INTELIGENTE\n').bold=True; p.runs[0].font.size=Pt(24); p.runs[0].font.color.rgb=RGBColor.from_string(OLIVE)
    r=p.add_run('Tecnologia, cultivo e sustentabilidade'); r.font.size=Pt(15); r.font.color.rgb=RGBColor.from_string(LIGHT)
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('\nProjeto técnico de engenharia de software e IoT\n\nDocumentação de planejamento e prototipação\n\n2026').font.size=Pt(12)
    doc.add_page_break()
    doc.add_heading('RESUMO',1); doc.add_paragraph('Este documento apresenta o planejamento técnico da Estufa Inteligente, uma solução IoT baseada em ESP32 para monitorar condições ambientais e controlar irrigação e ventilação. São descritos requisitos, componentes, GPIOs, arquitetura, desenvolvimento com VS Code e PlatformIO, simulação, MQTT, back-end, banco de dados, front-end, segurança, sustentabilidade, testes e cronograma. O documento registra o estado de protótipo: a implementação inicial do firmware está estruturada, enquanto circuito físico, integrações externas e validação em campo ainda dependem de execução e testes.')
    doc.add_heading('SUMÁRIO',1)
    for title,_,_ in sections: doc.add_paragraph(title, style='Normal')
    doc.add_page_break()
    for i,(title,body,extra) in enumerate(sections):
        doc.add_heading(title,1); doc.add_paragraph(body)
        for x in extra: doc.add_paragraph(x)
        if title.startswith('5 '):
            table=doc.add_table(rows=1, cols=2); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.style='Table Grid'
            for c,t in zip(table.rows[0].cells,['Componente','GPIO / interface']): c.text=t; shade(c,OLIVE); c.paragraphs[0].runs[0].font.color.rgb=RGBColor(255,255,255)
            for a,b in [('DHT22','GPIO 4'),('Umidade do solo','GPIO 34, ADC'),('LDR','GPIO 35, ADC'),('Relé da bomba','GPIO 26'),('Relé do ventilador','GPIO 27')]:
                cells=table.add_row().cells; cells[0].text=a; cells[1].text=b
        if title.startswith('6 '):
            doc.add_paragraph('FIGURA 1 - Arquitetura lógica: sensores → ESP32 → regras → atuadores; ESP32 → MQTT → back-end → banco → dashboard.', style='Caption')
        if title.startswith('10 '):
            t=doc.add_table(rows=1, cols=3); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
            for c,x in zip(t.rows[0].cells,['Cor','Hexadecimal','Aplicação']): c.text=x; shade(c,OLIVE); c.paragraphs[0].runs[0].font.color.rgb=RGBColor(255,255,255)
            for row in [('Verde-oliva','#384525','Títulos, navegação e contraste'),('Verde-claro','#B3B578','Estados secundários e gráficos'),('Bege','#F0EDDB','Fundo e áreas de apoio')]:
                cells=t.add_row().cells
                for c,x in zip(cells,row): c.text=x
        if i < len(sections)-1: doc.add_page_break()
    path=OUT/'Estufa_Inteligente_Documentacao.docx'; doc.save(path); return path

def build_pdf():
    path=OUT/'Estufa_Inteligente_Documentacao.pdf'; styles=getSampleStyleSheet(); body=ParagraphStyle('body', parent=styles['BodyText'], fontName='Times-Roman', fontSize=11, leading=16, alignment=TA_JUSTIFY, textColor=colors.HexColor('#222222')); head=ParagraphStyle('head', parent=styles['Heading1'], fontName='Times-Bold', fontSize=15, leading=20, textColor=colors.HexColor('#384525')); title=ParagraphStyle('title', parent=head, alignment=TA_CENTER, fontSize=22, leading=28)
    story=[Spacer(1,180),Paragraph('ESTUFA INTELIGENTE',title),Paragraph('Tecnologia, cultivo e sustentabilidade',ParagraphStyle('sub',parent=body,alignment=TA_CENTER,textColor=colors.HexColor('#B3B578'),fontSize=14)),Spacer(1,260),Paragraph('Documentação técnica de engenharia de software e IoT - 2026',ParagraphStyle('center',parent=body,alignment=TA_CENTER)),PageBreak(),Paragraph('RESUMO',head),Paragraph('Este documento apresenta o planejamento técnico da Estufa Inteligente, solução IoT baseada em ESP32 para monitoramento e automação de uma pequena estufa. O texto descreve requisitos, hardware, arquitetura, PlatformIO, simulação, MQTT, back-end, banco, dashboard, segurança, sustentabilidade e testes.',body),Spacer(1,16),Paragraph('SUMÁRIO',head)]
    story += [Paragraph(x[0],body) for x in sections] + [PageBreak()]
    for i,(t,b,e) in enumerate(sections):
        story += [Paragraph(t,head), Paragraph(b,body)] + [Paragraph(x,body) for x in e]
        if t.startswith('5 '): story += [Spacer(1,10),Table([['Componente','GPIO / interface'],['DHT22','GPIO 4'],['Umidade do solo','GPIO 34, ADC'],['LDR','GPIO 35, ADC'],['Relé da bomba','GPIO 26'],['Relé do ventilador','GPIO 27']], colWidths=[220,220], style=TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#384525')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.5,colors.HexColor('#B3B578')),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),10),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F0EDDB')])]))]
        if i < len(sections)-1: story.append(PageBreak())
    def footer(canvas, doc): canvas.saveState(); canvas.setFont('Helvetica',8); canvas.setFillColor(colors.HexColor('#384525')); canvas.drawCentredString(A4[0]/2,25,'Estufa Inteligente | Documentação técnica'); canvas.drawRightString(A4[0]-35,25,str(doc.page)); canvas.restoreState()
    SimpleDocTemplate(str(path),pagesize=A4,rightMargin=45,leftMargin=65,topMargin=50,bottomMargin=45).build(story,onFirstPage=footer,onLaterPages=footer); return path

if __name__=='__main__': print(build_docx()); print(build_pdf())
