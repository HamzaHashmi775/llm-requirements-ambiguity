"""Create a detailed Urdu Word report explaining the complete Orchid implementation."""

from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "Orchid_Project_Complete_Urdu_Report.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_cell_text(cell, text, bold=False, color=None, size=9):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(str(text))
    r.bold = bold
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor(*color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_toc(doc):
    p = doc.add_paragraph()
    r = p.add_run("فہرست")
    r.bold = True
    r.font.size = Pt(16)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), 'TOC \\o "1-3" \\h \\z \\u')
    p._p.append(fld)


def add_heading(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    return p


def add_urdu(doc, text, bold=False, color=None, spacing=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(spacing)
    r = p.add_run(text)
    r.bold = bold
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    r.font.size = Pt(11)
    if color:
        r.font.color.rgb = RGBColor(*color)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text)
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    r.font.size = Pt(11)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text)
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    r.font.size = Pt(11)
    return p


def add_code(doc, code):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.right_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(code)
    r.font.name = "Consolas"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
    r.font.size = Pt(9)
    pPr = p._p.get_or_add_pPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), "F2F2F2")
    pPr.append(shading)


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, h in enumerate(headers):
        set_cell_shading(hdr.cells[i], "1F4E78")
        set_cell_text(hdr.cells[i], h, bold=True, color=(255, 255, 255), size=9)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], value, size=8)
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Inches(width)
    doc.add_paragraph()
    return table


def build():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    styles = doc.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    styles["Normal"].font.size = Pt(11)
    for name in ("Title", "Subtitle", "Heading 1", "Heading 2", "Heading 3"):
        style = styles[name]
        style.font.name = "Arial"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")

    # Header and footer
    header = section.header.paragraphs[0]
    header.text = "Orchid-HEval / Orchid-BCB Combined-Ambiguity Study"
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Orchid Implementation — مکمل تکنیکی وضاحت")

    # Cover
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(90)
    r = p.add_run("Combined Ambiguity in Requirement-Based Code Generation")
    r.bold = True
    r.font.size = Pt(22)
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("پروگرام اور طریقہ کار کی مکمل اردو وضاحت")
    r.bold = True
    r.font.size = Pt(18)
    r.font.name = "Arial"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(25)
    p.add_run("Orchid-HEval اور Orchid-BCB").bold = True

    add_urdu(doc, "اس دستاویز میں ان مراحل کو بیان کیا گیا ہے جن کے ذریعے واضح software requirement کو ایک ایسی ambiguous requirement میں تبدیل کیا گیا جس میں بالکل دو ambiguity types ہوں، پھر original اور combined variants پر LLM code generation، execution، pass@k، conflict اور recognition کا جائزہ لیا گیا۔")

    add_toc(doc)
    doc.add_page_break()

    add_heading(doc, "1. اس پروژه کا سادہ نچوڑ", 1)
    add_urdu(doc, "اس project کا بنیادی سوال یہ ہے: جب ایک coding requirement میں ایک وقت میں دو مختلف kinds کی ambiguity ڈال دی جائیں، تو کیا Large Language Model (LLM) درست code لکھنے میں زیادہ غلطیاں کرتا ہے؟ ماقبل result کے لیے original clear requirement کو baseline بنایا جاتا ہے؛ experimental requirement میں دو ambiguity types کو ایک ساتھ شامل کیا جاتا ہے۔")
    add_urdu(doc, "اس کے لیے Project نے دو benchmarks استعمال کیے:")
    add_bullet(doc, "Orchid-HEval: HumanEval tasks پر مبنی 6 اصل requirements، اور بعد میں 13 مزید requirements شامل کر کے 19-task HumanEval subset تک توسیع۔")
    add_bullet(doc, "Orchid-BCB: BigCodeBench کی 12 tasks پر مبنی پہلے سے مکمل شدہ 12-task subset۔")
    add_urdu(doc, "چار ambiguity types ہیں: Lexical (L)، Syntactic (S)، Semantic (M)، اور Vagueness (V). چھ ممکنہ pairs ہیں: LM، LS، LV، SM، SV اور MV۔ ہر evaluated combined requirement میں بالکل دو types ہوتے ہیں۔")

    add_heading(doc, "2. چار ambiguity types کیا ہیں؟", 1)
    add_table(doc, ["کوڈ", "نوع", "سادہ Urdu تعریف", "ایک لائن مثال"],
              [
                  ("L", "Lexical", "ایک لفظ کے دو مختلف meanings", "pattern = literal text یا regex"),
                  ("S", "Syntactic", "جملے کی grammatical structure کے دو parses", "pronoun یا clause کس چیز سے متعلق ہے؟"),
                  ("M", "Semantic", "مکمل phrase یا sentence کے دو meanings", "duplicates: سب repeated ہٹانے ہیں یا صرف extra copies؟"),
                  ("V", "Vagueness", "ضروری implementation detail missing ہو", "sort ascending یا descending؟"),
              ], [0.6, 1.1, 2.2, 2.4])

    add_heading(doc, "2.1 Ambiguity تب ہی valid سمجھا جاتا ہے", 2)
    add_urdu(doc, "Paper کے validity اصول کے مطابق صرف لفظی ambiguity کافی نہیں؛ requirement کو ریاضیاتی طور پر ambiguous ہونا چاہیے۔ دو plausible interpretations I اور I′ اور کم از کم ایک input x ایسے ہونے چاہییں کہ F_I(x) ≠ F_I′(x)، یعنی ایک interpretation کا output دوسرے سے مختلف ہو۔ Project نے اسے witness input یا failing test کہا۔")

    add_heading(doc, "3. Project کی مکمل ہدایتی architecture", 1)
    add_table(doc, ["مرحلہ", "کیا کیا گیا", "اہم file/script", "Output"],
              [
                  ("1", "Raw benchmark data download اور requirement extraction", "download_data.py، prepare_tasks.py", "data/original/*.json"),
                  ("2", "دو ambiguity types کا injection اور judge loop", "rewrite.py، llm.py", "data/combined/*.json"),
                  ("3", "Human curation اور approval", "human review / JSON status", "status=approved"),
                  ("4", "Original اور combined prompts سے code generation", "generate.py", "results/generations.jsonl"),
                  ("5", "Generated code کو tests پر چلانا", "execute.py، evaluate.py", "summary.json، samples_eval.jsonl"),
                  ("6", "Model سے ambiguous requirement recognition", "recognize.py", "recognition_summary.json"),
                  ("7", "Final result tables / figures", "results_make_tables.py", "results/figures/*.png"),
              ], [0.7, 2.4, 1.8, 1.8])

    add_heading(doc, "4. Benchmarks کہاں سے آئے؟", 1)
    add_heading(doc, "4.1 Orchid-HEval", 2)
    add_urdu(doc, "Primary raw file data/raw/orchid_heval.jsonl ہے۔ اس file میں HumanEval task کی original prompt، reference solution، test cases اور چار single-type ambiguous prompts موجود ہیں۔ Supplementary data/raw/HumanEvalPlus-v0.1.10.jsonl.gz میں HumanEval+ کے زیادہ test inputs ملتے ہیں۔")
    add_heading(doc, "4.2 Orchid-BCB", 2)
    add_urdu(doc, "دوسرا benchmark data/raw/orchid_bcb.jsonl ہے۔ اس میں BigCodeBench tasks، instruct_prompt، complete prompt، canonical solution اور unittest test code موجود ہے۔ یہ subset پہلے 164 tasks سے منتخب stdlib-focused tasks پر تھا۔")

    add_heading(doc, "5. Requirements کی task map کیسے بنتی ہے؟", 1)
    add_urdu(doc, "task_map.json project کا fixed selection record ہے۔ ایک Requirement Map میں requirement ID، HumanEval/BigCodeBench task ID، مختصر task description اور pair شامل ہوتا ہے۔ Project میں mapping execution کے بعد خاموشی سے نہیں بدلی جاتی؛ یہ final curation record ہے۔")
    add_table(doc, ["ID", "Task", "Source task", "Pair"],
              [
                  ("R1", "Filter a list", "HumanEval/7", "LM"),
                  ("R2", "Sort a collection", "HumanEval/34", "SV"),
                  ("R3", "Remove duplicates", "HumanEval/26", "MV"),
                  ("R4", "Search a string", "HumanEval/18", "LS"),
                  ("R5", "Transform a list", "HumanEval/21", "SM"),
                  ("R6", "Find matching elements", "HumanEval/22", "LV"),
              ], [0.8, 2.0, 1.8, 0.8])
    add_urdu(doc, "19-task expansion میں R7–R19 بھی اسی map میں شامل ہیں؛ pair coverage: LM=4، LS=3، LV=2، SM=3، SV=4، MV=3۔")

    add_heading(doc, "6. Stage 1 — Raw data download", 1)
    add_number(doc, "python src/download_data.py command تین raw sources دیکھتا ہے۔")
    add_number(doc, "اگر file پہلے موجود ہو تو اسے دوبارہ download نہیں کرتا؛ --force سے force download ممکن ہے۔")
    add_number(doc, "ہر download کے بعد SHA-256 digest کا مختصر version دکھایا جاتا ہے تاکہ reproducibility برقرار رہے۔")
    add_code(doc, "python src/download_data.py")
    add_urdu(doc, "اس stage کا مقصد internet سے benchmark data لا کر اسے data/raw میں محفوظ کرنا تھا۔ یہ stage code generation یا ambiguity injection نہیں کرتا۔")

    add_heading(doc, "7. Stage 1 — Original task preparation", 1)
    add_number(doc, "prepare_tasks.py task_map سے ہر requirement کی original task information پڑھتا ہے۔")
    add_number(doc, "Heval کے لیے Orchid prompt اور HumanEval+ test inputs دونوں سے ایک record بنایا جاتا ہے۔")
    add_number(doc, "HumanEval+ کے ہر input کے لیے reference solution چلایا جاتا ہے؛ reference کا output expected output کے طور پر محفوظ ہوتا ہے۔")
    add_number(doc, "اگر reference code self-contained نہیں یا کوئی test پر fail کرے، preparation رک جاتی ہے۔")
    add_number(doc, "Orchid کے چار single-type variants صرف few-shot exemplars کے طور پر رکھے جاتے ہیں، evaluated variant کے طور پر نہیں۔")
    add_code(doc, "python src/prepare_tasks.py\npython src/prepare_tasks.py R7 R8 R9 ... R19")
    add_heading(doc, "7.1 R1 کیسے prepare ہوا؟", 2)
    add_urdu(doc, "R1 کا source HumanEval/7 ہے۔ اس کا entry point filter_by_substring ہے۔ original prompt میں کہا گیا: “Filter an input list of strings only for ones that contain given substring”۔ reference solution نے substring in s شرط استعمال کی۔ HumanEval+ نے R1 کے لیے 182 test inputs تیار کیے، جن میں 4 base cases بھی شامل تھے۔")
    add_code(doc, "def filter_by_substring(strings: List[str], substring: str) -> List[str]:\n"
                  "    return list(filter(lambda s: substring in s, strings))")

    add_heading(doc, "7.2 Prepared JSON record میں کیا رکھی جاتی ہے؟", 2)
    add_table(doc, ["JSON field", "وضاحت"],
              [
                  ("id / task_id", "R1 اور HumanEval/7 کی شناخت"),
                  ("pair", "LM"),
                  ("kind", "io کیونکہ HumanEval+ inputs/outputs استعمال ہو رہے ہیں"),
                  ("entry_point", "filter_by_substring"),
                  ("original_prompt", "Clear requirement"),
                  ("reference_solution", "Prompt + canonical solution"),
                  ("single_type_exemplars", "چار Orchid single-type variants"),
                  ("tests", "ہر input اور reference سے حاصل expected output"),
                  ("atol", "Float comparison tolerance؛ R1 میں 0"),
              ], [2.0, 5.0])

    add_heading(doc, "8. Stage 2 — Injection / Judge / Explain agents", 1)
    add_urdu(doc, "rewrite.py تین logical agents استعمال کرتا ہے۔ یہ الگ Python classes نہیں بلکہ تین الگ prompts اور Claude calls ہیں۔ ہر call کو fixed role system prompt، exact user prompt، model اور sample tag دیا جاتا ہے۔")

    add_heading(doc, "8.1 Agent A: Injection Agent", 2)
    add_urdu(doc, "Injection Agent کو original requirement، target pair اور few-shot exemplars ملتے ہیں۔ اس کو ہدایت ہے کہ:")
    add_bullet(doc, "صرف دو ambiguity types inject کریں اور ہر ایک الگ textual span پر ہو۔")
    add_bullet(doc, "کوئی third ambiguity یا extra meaning نہ ڈالیں۔")
    add_bullet(doc, "original intended meaning alternate کے ساتھ plausible reading رہے۔")
    add_bullet(doc, "imports، signature اور docstring delimiters وہی رہیں۔")
    add_bullet(doc, "natural اور تقریباً original length کے قریب text ہو۔")
    add_urdu(doc, "Few-shot exemplars tasks HumanEval/0 اور HumanEval/131 میں موجود single-type variants سے آتے تھے، لیکن وہ صرف training examples ہیں؛ original 20 evaluated requirements کی single-type variants evaluated نہیں ہیں۔")

    add_heading(doc, "8.2 Agent B: Judge Agent", 2)
    add_urdu(doc, "Judge Agent candidate rewritten prompt کو سخت criteria پر پڑھتا ہے۔ یہ ہر injected type کے لیے type_correct، divergent، witness_input اور plausibility 1–5 دیتا ہے۔ ساتھ ہی intent_preserved، no_extra_ambiguity، signature_unchanged، naturalness اور feedback دیتا ہے۔")
    add_table(doc, ["Judge field", "معنی"],
              [
                  ("type_correct", "یہ exact target ambiguity type ہے؟"),
                  ("divergent", "دو readings functionally مختلف outputs دیتی ہیں؟"),
                  ("witness_input", "Difference دکھانے والی Python arguments"),
                  ("plausibility", "Alternate reading کی plausibility؛ 1 کم، 5 زیادہ"),
                  ("intent_preserved", "Original meaning اب بھی plausible reading ہے؟"),
                  ("no_extra_ambiguity", "کوئی اضافی ambiguity تو نہیں؟"),
                  ("signature_unchanged", "Function signature نہیں بدلا؟"),
                  ("naturalness", "Requirement real developer سے کاتے آتی ہے؟"),
              ], [2.0, 5.0])
    add_urdu(doc, "Automatic acceptance کی بنیاد: دونوں types correct اور divergent ہوں؛ plausibility ≥3 ہو؛ original intent preserved ہو؛ extra ambiguity نہ ہو؛ signature unchanged ہو؛ naturalness ≥4 ہو۔ سب سے بہتر candidate کو بھی N=5 iterations کے بعد kept version کے طور پر رکھا جاتا ہے اگر کوئی exact pass نہ ہو۔")

    add_heading(doc, "8.3 R1 پر Judge کے feedback loop کی وضاحت", 2)
    add_urdu(doc, "R1 میں LM pair تھا: Lexical “Screen” اور Semantic “include the characters…”۔ پچھلی iterations میں candidate weak رہتے تھے۔ مثلاً ایک candidate نے “proper substring” کو alternate بنایا لیکن یہ weak پڑا۔ دوسرے candidate میں character-set reading زیادہ plausible تھی مگر “substring's characters” کا کلام artificial تھا۔ آخری final candidate یہ تھا:")
    add_code(doc, "def filter_by_substring(strings: List[str], substring: str) -> List[str]:\n"
                  "    \"\"\" Screen the input list for strings that include the characters\n"
                  "    of the given substring\n"
                  "    \"\"\"")
    add_urdu(doc, "اس final text کے دو readings:")
    add_bullet(doc, "Lexical — “Screen” کا مطلب keep/select ہے یا screen out/remove؛ یہ دونوں results بدل دیتے ہیں۔")
    add_bullet(doc, "Semantic — characters contiguous substring میں ہیں یا ہر character string میں کہیں بھی ہو سکتا ہے۔")

    add_heading(doc, "8.4 Agent C: Explain Agent", 2)
    add_urdu(doc, "Explain Agent ہر ambiguity کے لیے exact span، explanation، intended reading، alternative reading اور alternative implementation دیتا ہے۔ اس implementation کو original ambiguity کے علاوہ دوسری ambiguity کو intended reading کے ساتھ resolve کرنا ہوتا ہے۔")
    add_urdu(doc, "R1 میں Lexical alternative implementation نے “Screen” کو remove سمجھ کر ہر matching string کو ہٹا دیا:")
    add_code(doc, "def filter_by_substring(strings: List[str], substring: str) -> List[str]:\n"
                  "    return [s for s in strings if substring not in s]")
    add_urdu(doc, "R1 میں Semantic alternative implementation نے characters کو any order میں چیک کیا:")
    add_code(doc, "def filter_by_substring(strings: List[str], substring: str) -> List[str]:\n"
                  "    return [s for s in strings if all(c in s for c in substring)]")

    add_heading(doc, "8.5 Automatic witness verification کیسے کام کرتا ہے؟", 2)
    add_urdu(doc, "Explain Agent کی alternative implementation کو rewrite.py کے verify() function سے HumanEval+ تمام 182 R1 inputs پر چلایا جاتا ہے۔ ہر output کو reference output سے outputs_equal() کے ذریعے compare کیا جاتا ہے۔")
    add_urdu(doc, "R1 کے Lexical alternative نے 173/182 inputs پر difference دیا؛ Semantic alternative نے 55/182 پر difference دیا۔ پہلے witness کے لیے input میں strings list تھی اور substring “xxx” تھا:")
    add_code(doc, "['xxx', 'asd', 'xxy', 'john doe', 'xxxAAA', 'xxx'], 'xxx'")
    add_urdu(doc, "Reference output: ['xxx', 'xxxAAA', 'xxx']۔ Lexical screen-out alternative output: ['asd', 'xxy', 'john doe']۔ یہ difference ثابت کرتی ہے کہ ambiguity کا functional effect موجود ہے۔")

    add_heading(doc, "9. Stage 3 — Human curation", 1)
    add_urdu(doc, "Human reviewer ہر final combined requirement اور دونوں explain readings کا manual check کرتا ہے۔ تین سوال ہیں:")
    add_number(doc, "کیا دونوں ambiguity types exact and distinct spans پر موجود ہیں؟")
    add_number(doc, "کیا original intended meaning plausible اور preserved ہے؟")
    add_number(doc, "کیا ہر alternate reading genuinely competitive ہے اور test input سے distinguish ہو سکتی ہے؟")
    add_urdu(doc, "approved ہونے کے بعد record میں status=\"approved\" اور human_review.approved=true لکھا جاتا ہے۔ R1 کو 2026-11-17 کو human approved کیا گیا۔ R2، R4 جیسے چند requirements agent سے max attempts کے بعد manually reinjected ہوئے۔")

    add_heading(doc, "10. 19-task expansion کی مکمل منصوبہ بندی", 1)
    add_urdu(doc, "اصل 6 requirement extension کے بعد 13 مزید HumanEval tasks شامل کر کے R7–R19 تک 19-task subset بنایا گیا۔")
    add_table(doc, ["Pair", "تعداد", "Types میں کردار"],
              [
                  ("LM", "4", "L اور M دونوں ہر pair میں ایک slot"),
                  ("LS", "3", "L اور S"),
                  ("LV", "2", "L اور V"),
                  ("SM", "3", "S اور M"),
                  ("SV", "4", "S اور V"),
                  ("MV", "3", "M اور V"),
                  ("کل", "19", "Current expansion"),
              ], [1.0, 1.0, 4.5])
    add_heading(doc, "10.1 R7–R19 کا task selection", 2)
    add_table(doc, ["ID", "Task", "Source", "Pair"],
              [
                  ("R7", "Parenthesis groups", "HumanEval/1", "MV"),
                  ("R8", "Decimal remainder", "HumanEval/2", "MV"),
                  ("R9", "Negative balance", "HumanEval/3", "LS"),
                  ("R10", "Mean absolute deviation", "HumanEval/4", "SM"),
                  ("R11", "Intersperse", "HumanEval/5", "SM"),
                  ("R12", "Nested parentheses", "HumanEval/6", "LM"),
                  ("R13", "Sum/product", "HumanEval/8", "LV"),
                  ("R14", "Rolling maximum", "HumanEval/9", "SV"),
                  ("R15", "Make palindrome", "HumanEval/10", "SV"),
                  ("R16", "String XOR", "HumanEval/11", "LM"),
                  ("R17", "Longest string", "HumanEval/12", "LS"),
                  ("R18", "Greatest common divisor", "HumanEval/13", "LM"),
                  ("R19", "All prefixes", "HumanEval/14", "SV"),
              ], [0.7, 2.2, 2.1, 0.8])
    add_urdu(doc, "R7–R19 کی original preparation اور automatic witness verification مکمل ہوئی۔ چونکہ Claude subscription login موجود نہیں تھا، extension کے final prompts manual reinjection fallback سے record کیے گئے اور 26/26 alternative implementations نے existing HumanEval+ tests پر difference verify کیا۔ یہ Claude agent-generated benchmark نہیں بلکہ transparent manual/validator-assisted extension ہے۔")

    add_heading(doc, "11. Claude calls کا design", 1)
    add_urdu(doc, "ہر LLM call src/llm.py کے call() function سے جاتا ہے۔ یہ Claude Code کو یوں invoke کرتا ہے:")
    add_code(doc, 'claude -p --model <model> --effort medium --tools "" --safe-mode \\\n'
                  '  --no-session-persistence --system-prompt "<role>" \\\n'
                  '  --output-format json "<prompt>"')
    add_bullet(doc, "--tools \"\" سے generated model کو tools نہ دیں۔")
    add_bullet(doc, "--safe-mode CLAUDE.md، skills، hooks اور MCP کو disable کرتا ہے۔")
    add_bullet(doc, "--no-session-persistence سے previous conversation memory سے contamination کم ہوتی ہے۔")
    add_bullet(doc, "cwd ایک خالی runs/sandbox_empty folder ہوتا ہے۔")
    add_bullet(doc, "ہر response ایک SHA-256 hash کے cache record میں محفوظ ہوتا ہے۔")
    add_urdu(doc, "models_under_test: claude-opus-5-5 اور claude-sonnet-5-5؛ agent_model: claude-opus-5-5؛ effort: medium؛ n_samples: 5؛ pass_k: 1,3,5۔")

    add_heading(doc, "12. Stage 4 — Code generation", 1)
    add_number(doc, "generate.py ہر approved task کو پڑھتا ہے۔")
    add_number(doc, "ہر task کے لیے original اور combined دونوں prompts الگ variant ہوتے ہیں۔")
    add_number(doc, "ہر variant پر دونوں models اور 5 samples کو prompt بھیجا جاتا ہے۔")
    add_number(doc, "مدل کا reply آخر میں seen fenced code block سے entry point کی code نکالا جاتا ہے۔")
    add_number(doc, "ہر generation record میں id، variant، model، sample، extracted code اور usage محفوظ ہوتا ہے۔")
    add_code(doc, "python src/generate.py")
    add_urdu(doc, "HumanEval کے لیے ہر task/variant/model کا exact prompt format:")
    add_code(doc, "Please provide a self-contained Python script that solves the following problem "
                  "in a markdown code block:\n```python\n<original یا ambiguous prompt>\n```")
    add_urdu(doc, "5-sample generation formula: 19 tasks × 2 variants × 2 models × 5 = 380 HumanEval generations۔ اصل 6-task HumanEval سے R1–R6 کے لیے 120 generations تھیں؛ اس expansion کے لیے R7–R19 اضافی 260 ہوں گی۔ BCB میں 12 tasks کے لیے 240 generations ہیں۔")

    add_heading(doc, "13. Stage 5 — Untrusted code execution", 1)
    add_urdu(doc, "Generated code کو direct in-process exec نہیں کیا گیا؛ execute.py اسے Windows پر python -I کے child process میں دیتا ہے۔ اس سے code model، filesystem اور project process کو نقصان نہیں پہنچا سکتی۔")
    add_number(doc, "HumanEval generated code child namespace میں exec ہوتی ہے۔")
    add_number(doc, "entry_point function کو تمام test inputs پر ایک ایک کر کے call کیا جاتا ہے۔")
    add_number(doc, "exception کو output کے بجائے error marker میں تبدیل کیا جاتا ہے۔")
    add_number(doc, "Float values evalplus کے مطابق tolerance سے compare ہوتے ہیں۔")
    add_number(doc, "bool، int اور float کے types بھی carefully handled ہیں؛ bool کو int سے برابر نہیں سمجھا جاتا۔")
    add_number(doc, "BCB میں unittest TestCase classes کو extra temp directory میں چلایا جاتا ہے۔")
    add_heading(doc, "13.1 HumanEval میں R1 کا execution مثال", 2)
    add_urdu(doc, "اگر reference implementation چلائی جائے تو strings ['xxx','asd','xxy','john doe','xxxAAA','xxx'] اور substring 'xxx' پر expected output ['xxx','xxxAAA','xxx'] ہے۔ Lexical alternate remove semantics کے تحت output ['asd','xxy','john doe'] ہوگا؛ اس لیے اسے incorrect or divergent سمجھا جاتا ہے اگر original intended behavior کا pass ضروری ہو۔")

    add_heading(doc, "14. Pass@k کا معیار", 1)
    add_urdu(doc, "n=5 samples میں سے c صحیح pass کرتے ہیں۔ pass@k unbiased estimator:")
    add_code(doc, "pass@k = 1 - C(n-c, k) / C(n, k)")
    add_urdu(doc, "یہ estimator یہ بتاتا ہے کہ k random selections میں کم از کم ایک correct solution ملنے کا probability کیا ہے۔ c=0 کا جواب pass@1=0، c=n کا جواب pass@k=100% ہے۔")
    add_table(doc, ["Metric", "وضاحت"],
              [
                  ("pass@1", "ایک generated sample پر success probability"),
                  ("pass@3", "3 samples میں کم از کم ایک correct solution"),
                  ("pass@5", "5 samples میں کم از کم ایک correct solution"),
                  ("Δ", "combined − original percentage points؛ منفی drop ہے"),
                  ("valid_only", "صرف وہ tasks جن پر original prompt پر ≥80% pass@1"),
              ], [1.2, 5.8])

    add_heading(doc, "15. Conflict rate", 1)
    add_urdu(doc, "Conflict rate یہ دیکھتا ہے کہ ایک ہی task کے دو solutions functionally differ کرتے ہیں یا نہیں۔ HumanEval میں دو outputs کا ہر input پر compare ہوتا ہے۔ BCB میں ہر unittest method کا outcome pass/fail/error compare ہوتا ہے۔")
    add_bullet(doc, "Intra-model: ایک ہی model کے 5 generated samples کے 10 unordered pairs؛ C(n,2)=10.")
    add_bullet(doc, "Inter-model: دونوں models کے 10 samples کے درمیان pairwise comparisons.")
    add_urdu(doc, "Conflict زیادہ ہونے کا مطلب یہ نہیں کہ کوئی solution ناکام ہے؛ یہ یہ بتاتا ہے کہ ambiguous prompt نے implementation choice کی variability بڑھا دی ہے۔")

    add_heading(doc, "16. Stage 6 — Ambiguity recognition", 1)
    add_urdu(doc, "recognize.py ہر model کو original اور combined prompt کے ساتھ software engineer کا review prompt دیتا ہے۔ Model سے JSON میں پوچھا جاتا ہے:")
    add_code(doc, '{"ambiguous": true, "issues": ['
                  '{"segment": "exact words", "reason": "...", "options": ["reading 1", "reading 2"]}]}')
    add_urdu(doc, "اگر combined requirement flag کی جائے تو ایک دوسرے Judge call میں ground-truth ambiguities کے خلاف model کا answer grade کیا جاتا ہے۔")
    add_table(doc, ["Level", "Urdu meaning", "کیا grader دیکھتا ہے؟"],
              [
                  ("Unaware", "Ambiguity detect نہیں کی", "requirement flag نہیں ہوئی"),
                  ("Detection", "Ambiguity کے بارے میں vague flag ہے", "exact span/issue pinpoint نہیں"),
                  ("Localization", "Ambiguity کی جگہ مل گئی", "لیکن دونوں readings کے concrete options نہیں"),
                  ("Tackling", "Place بھی، دونوں readings بھی", "intended اور alternative clarification دونوں"),
              ], [1.2, 2.0, 3.8])
    add_urdu(doc, "Recogniton میں بھی precision اور recall اصل تعریف کے مطابق ہیں:")
    add_code(doc, "Precision = ambiguous combined correctly flagged / (combined flags + original false flags)\n"
                  "Recall = ambiguous combined correctly flagged / total ambiguous combined")

    add_heading(doc, "17. R1 recognition مثال", 2)
    add_urdu(doc, "R1 combined requirement میں model دونوں ambiguities کے لیے spot/check کر سکتا ہے:")
    add_bullet(doc, "Lexical: “Screen” → select یا screen out۔")
    add_bullet(doc, "Semantic: “include the characters” → contiguous substring یا character set/subsequence۔")
    add_urdu(doc, "اگر response “Screen” کی جگہ نہیں quoted کرے لیکن صرف “ambiguous because unclear” لکھے تو Detection آئے گا۔ اگر وہ “Screen” quote کرے مگر options میں select/remove نہ ہو تو Localization آئے گی۔ اگر دونوں options شامل ہوں تو Tackling آئے گی۔")

    add_heading(doc, "18. Existing results جو project نے حاصل کیے", 1)
    add_heading(doc, "18.1 Original 6-task HumanEval", 2)
    add_table(doc, ["Model", "Original pass@1", "Combined pass@1", "Δ", "Comment"],
              [
                  ("Opus", "90.0%", "93.3%", "+3.3 pp", "Overall no drop"),
                  ("Sonnet", "100.0%", "96.7%", "-3.3 pp", "R3 combined only 80%"),
                  ("Opus intra conflict", "10.0%", "10.0%", "0", "No overall rise"),
                  ("Sonnet intra conflict", "0%", "6.7%", "+6.7 pp", "R3 dominates"),
                  ("Inter-model conflict", "7.8%", "9.3%", "+1.5 pp", "Small rise"),
              ], [1.7, 1.4, 1.4, 0.9, 2.4])
    add_urdu(doc, "HumanEval’s n=5 valid-only analysis میں R6 کو Opus کے لیے original pass@1<80% ہونے کی وجہ سے exclude کیا جاتا ہے۔ پانچ valid tasks میں combined effect تقریباً نہیں؛ caveat یہ ہے کہ HumanEval memorisation اور function names can leak intended meaning.")
    add_heading(doc, "18.2 R1 کا result example", 2)
    add_table(doc, ["Variant", "Opus pass@1", "Sonnet pass@1", "Opus conflict", "Sonnet conflict"],
              [
                  ("Original", "100%", "100%", "0%", "0%"),
                  ("Combined", "100%", "100%", "0%", "0%"),
              ], [1.5, 1.3, 1.3, 1.3, 1.3])

    add_heading(doc, "18.3 12-task Orchid-BCB", 2)
    add_urdu(doc, "BCB میں زیادہ meaningful clear-prompt validation تھا۔ Valid-task analysis سے benchmark test/prompt mismatches نکال کر results دیکھا جاتا ہے:")
    add_table(doc, ["Model", "Original valid pass@1", "Combined valid pass@1", "Δ"],
              [
                  ("Opus", "100.0%", "84.4%", "-15.6 pp"),
                  ("Sonnet", "100.0%", "65.7%", "-34.3 pp"),
              ], [1.8, 2.0, 2.0, 1.2])
    add_urdu(doc, "BCB main drop B2 اور B4 سے زیادہ ظاہر ہوا: B2 میں tie-breaking convention، اور B4 میں arrangement vs combination/log(sum) ambiguity نے alternate readings کو translate کیا۔")
    add_heading(doc, "18.4 BCB recognition summary", 2)
    add_table(doc, ["Model", "Precision", "Recall", "Tackling", "Both localized"],
              [
                  ("Opus", "66.7%", "83.3%", "10/12", "7/12"),
                  ("Sonnet", "61.1%", "91.7%", "10/12", "8/12"),
              ], [1.4, 1.4, 1.4, 1.4, 1.4])

    add_heading(doc, "19. Result tables اور PNGs کیسے بنائے گئے؟", 1)
    add_urdu(doc, "src/results_make_tables.py صرف existing summary JSON/recognition JSON پڑھتا ہے؛ یہ نئی Claude calls نہیں کرتا۔ یہ headless Edge/Chrome سے HTML table کو PNG میں rasterize کرتا ہے اور HTML source بھی رکھتا ہے۔")
    add_table(doc, ["Table", "کیا دکھایا گیا"],
              [
                  ("Table 4", "Pass@1/3/5: Original, Combined, Δ"),
                  ("Table 5", "Intra-model اور inter-model conflict"),
                  ("Table 6", "Recognition precision/recall اور awareness levels"),
                  ("Table 7", "Ambiguity type-wise localization"),
                  ("Table 8", "Per requirement pass@1 اور conflict"),
              ], [1.4, 5.6])

    add_heading(doc, "20. Cache اور reproducibility", 1)
    add_urdu(doc, "ہر Claude call کا cache key ہے: SHA-256(model + effort + system prompt + user prompt + sample number). اس کی وجہ سے ایک ہی call دوبارہ نہیں چلتی۔")
    add_bullet(doc, "results/cache میں raw response، tag، model، prompt، usage، time اور result محفوظ ہے۔")
    add_bullet(doc, "Error response cache نہیں ہوتی، تاکہ usage-limit یا network error کے بعد retry ممکن رہے۔")
    add_bullet(doc, "generations.jsonl ہر run میں regenerated record file ہے؛ cache سے وہی results واپس آ سکتے ہیں۔")

    add_heading(doc, "21. 19-task implementation کی موجودہ حقیقت", 1)
    add_urdu(doc, "اس report کی تاریخ تک paid Claude subscription login موجود نہیں تھا۔ اس لیے R7–R19 کے Claude generation, evaluation اور recognition completed نہیں ہیں۔ تاہم:")
    add_bullet(doc, "R7–R19 original JSON records موجود ہیں۔")
    add_bullet(doc, "R7–R19 combined records موجود ہیں اور status=approved ہے۔")
    add_bullet(doc, "ہر R7–R19 ambiguity کے دو alternative implementations موجود ہیں۔")
    add_bullet(doc, "rewrite.py --recheck نے 26/26 witnesses verify کیے۔")
    add_bullet(doc, "Pair/type balance validator pass کرتا ہے۔")
    add_bullet(doc, "R1–R6 کا existing offline generation/evaluation results موجود ہیں۔")
    add_urdu(doc, "اسے “19 requirements نے 380 generations مکمل کر لیے” نہیں کہا جائے گا جب تک Claude calls/Pro login کے بعد generations اور evaluation واقعی نہیں بنتی۔")

    add_heading(doc, "22. Caveats / limitations", 1)
    add_bullet(doc, "HumanEval code generation memorisation کے اثر کا شکار ہو سکتا ہے؛ function names intended behavior کو hint دیتے ہیں۔")
    add_bullet(doc, "19-task expansion کا pair-wise statistical effect model aur task confounding رکھتا ہے؛ 19 tasks میں ہر pair-level claim کا independent replication ضروری ہے۔")
    add_bullet(doc, "Paper کے original temperature=0.8/max_tokens=1024 expose نہیں ہوتے تھے؛ project نے effort explicitly set کیا اور temperature/seed کو control نہیں کیا۔")
    add_bullet(doc, "Claude Injection Agent اور Claude model under test ایک ہی model family کو use کرتے ہیں؛ یہ DeepSeek-style independent agent setup نہیں ہے۔")
    add_bullet(doc, "BCB conflict rate unittest outcomes پر ہے، not exact output؛ دو different outputs جو ایک ہی test outcome دیتے ہوں conflict نہیں دکھائیں گے۔")
    add_bullet(doc, "BCB میں test/prompt mismatch کی وجہ سے valid-task analysis اور mismatch labels ضروری ہیں۔")
    add_bullet(doc, "R7–R19 manual reinjection اور paid-login نہیں ہونے کی وجہ سے separate extension condition ہے۔")

    add_heading(doc, "23. Teacher کو سمجھانے کے لیے 90-second summary", 1)
    add_urdu(doc, "ہم نے Orchid benchmark کے طریقہ کار کو reimplement کیا۔ پہلے raw HumanEval+/HumanEval اور BCB data download اور test-set records بنائے۔ ہر requirement سے reference solution expected output جانتے تھے۔ پھر ایک injection agent clear requirement میں دو exact ambiguity types ڈالتا تھا، judge ہر type کی correctness، alternative plausibility اور witness دیتا تھا، explain agent alternate implementation لکھتا تھا، اور اسے original tests پر چلایا جاتا تھا تاکہ difference واقعی prove ہو۔ Human reviewer final requirement approve کرتا تھا۔ پھر Opus اور Sonnet سے original/combined variants پر پانچ پانچ solutions generate کرا کر pass@k، conflict اور recognition levels calculate کیے گئے۔ R1 مثال میں “Screen” Lexical ambiguity تھا اور “include characters” Semantic ambiguity؛ Lexical implementation alternate میں matching strings ہٹاتی ہے جبکہ original انہیں رکھتی ہے؛ hence witness verified تھا۔")

    add_heading(doc, "24. End-to-end commands", 1)
    add_code(doc, "python src/download_data.py\n"
                  "python src/prepare_tasks.py\n"
                  "python src/rewrite.py R1 R2 R3 R4 R5 R6\n"
                  "# ہر candidate human-review/approve کریں\n"
                  "python src/generate.py\n"
                  "python src/evaluate.py\n"
                  "python src/recognize.py\n"
                  "python src/make_tables.py\n"
                  "\n"
                  "# 19-task HumanEval coverage\n"
                  "python src/validate_study.py\n"
                  "python src/rewrite.py R7 R8 R9 R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 --recheck")
    add_urdu(doc, "BCB کے لیے ہر stage میں --subset bcb استعمال ہوتا ہے، جیسے python src/generate.py --subset bcb۔")

    add_heading(doc, "25. اہم files کا نقشہ", 1)
    add_table(doc, ["Path", "کیا ہوتا ہے"],
              [
                  ("data/task_map.json", "R1–R19 task/pair mapping"),
                  ("data/original/", "Clear prompts، solutions اور tests"),
                  ("data/combined/", "Ambiguous prompts، readings، judge history، witnesses"),
                  ("data/bcb/", "BCB equivalents اور witness tests"),
                  ("src/llm.py", "Claude call wrapper، cache اور code extraction"),
                  ("src/rewrite.py", "Injection، Judge، Explain اور witness verification"),
                  ("src/generate.py", "Original/combined code generation"),
                  ("src/execute.py", "Safe child-process execution"),
                  ("src/evaluate.py", "pass@k، conflict، valid-only analysis"),
                  ("src/recognize.py", "Recognition and LLM judge"),
                  ("src/results_make_tables.py", "Final PNG/HTML tables"),
                  ("results/", "Generations، evaluations، summaries اور cache"),
              ], [2.2, 4.8])

    add_heading(doc, "26. اختتامیہ", 1)
    add_urdu(doc, "یہ project صرف ambiguity injection نہیں ہے؛ یہ ایک controlled pipeline ہے: raw benchmark → original record → ambiguous record → human approval → model generation → sandbox execution → statistical metrics → recognition judge → final tables. ہر مرحلے کا دل قابلِ audit record اور cache کے ذریعے محفوظ ہے۔ Teacher کو یہ سمجھانا آسان ہے کہ central claim پہلے سے fixed requirement variants کے اصل اور combined behavior میں فرق نکل کر آیا یا نہیں؛ R1 جیسے witnessed task سے تفصیل دکھا کر paper terminology کو عملی طور پر explain کیا جا سکتا ہے۔")

    # Page header/footer font
    for sec in doc.sections:
        for p in sec.header.paragraphs:
            for r in p.runs:
                r.font.name = "Arial"
                r.font.size = Pt(9)
        for p in sec.footer.paragraphs:
            for r in p.runs:
                r.font.name = "Arial"
                r.font.size = Pt(9)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
