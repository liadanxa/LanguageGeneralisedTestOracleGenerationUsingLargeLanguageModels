import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-46b-bundle"
JVM11 = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

# Locate the mis-placed helper jar (one level above jpype/__init__.py)
pkg_dir = os.path.dirname(jpype.__file__)  # ...\site-packages\jpype
site_pkgs = os.path.dirname(pkg_dir)  # ...\site-packages
helper_jar = os.path.join(site_pkgs, "org.jpype.jar")
assert os.path.exists(helper_jar), f"Missing helper jar at {helper_jar}"

# Build classpath: bundle classes + all libs + helper jar
cp = [
         os.path.join(BUNDLE, "classes"),
     ] + glob.glob(os.path.join(BUNDLE, "lib", "*.jar"))  # lib may have 0 jars
cp.append(helper_jar)
classpath = os.pathsep.join(cp)

# Start the JVM (pass JDK 11 explicitly)
if not jpype.isJVMStarted():
    jpype.startJVM(
        JVM11,
        "-ea",
        "-Duser.timezone=America/Los_Angeles",
        classpath=classpath,
        convertStrings=True,
    )

# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from jpype.types import JChar

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================

# ==============================================================================

# === injected: results collector (lightweight) ======================
# This header is safe to duplicate; guards avoid redefinition.
if "__JPYPE_REFINED_COLLECTOR__" not in globals():
    __JPYPE_REFINED_COLLECTOR__ = True
    try:
        import os
        import pandas as _pd  # pandas is used if available
    except Exception:
        _pd = None

    if "RESULT_ROWS" not in globals():
        RESULT_ROWS = []  # list of dicts: {"test": ..., "expected": ..., "actual": ...}

    def __record_result__(test_id: str, expected: str, actual):
        # Keep string form of actual so Java objects won't break Excel serialization
        try:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": str(actual)})
        except Exception as _e:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": f"__record_error__: {_e}"})
        # Refresh Excel on every record; safe if file is run block-by-block
        try:
            if _pd is not None:
                _xlsx = os.path.splitext(__file__)[0] + "_results.xlsx"
                _pd.DataFrame(RESULT_ROWS).to_excel(_xlsx, index=False)
        except Exception:
            # Silently ignore if writing fails mid-run; later records will retry.
            pass
# ===================================================================



# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from java.io import StringWriter
from java.nio import CharBuffer
from org.apache.commons.lang import StringEscapeUtils

# Handy aliases for casting with JObject
Object = JClass("java.lang.Object")
String = JClass("java.lang.String")
Number = JClass("java.lang.Number")
Double = JClass("java.lang.Double")
Float  = JClass("java.lang.Float")
Integer= JClass("java.lang.Integer")
Long   = JClass("java.lang.Long")
Short  = JClass("java.lang.Short")
Byte   = JClass("java.lang.Byte")
Boolean= JClass("java.lang.Boolean")
Character = JClass("java.lang.Character")
Comparable = JClass("java.lang.Comparable")
CharSequence = JClass("java.lang.CharSequence")

# Test 20
# --- translated method: test20 ---
string0 = "aelig"
result = oracle_escapeJava(StringEscapeUtils, "aelig")
__record_result__('test20', 'PASSING', result)

# Test 866
# --- translated method: test866 ---
stringEscapeUtils0 = StringEscapeUtils()
string0 = "mdash"
result = oracle_escapeJava(StringEscapeUtils, "mdash")
__record_result__('test866', 'PASSING', result)

# Test 52
# --- translated method: test52_dup1 ---
string0 = "\"My'Z'hv"
string1 = StringEscapeUtils.escapeJava("\"My'Z'hv")
string2 = "@`"
result = oracle_escapeJava(StringEscapeUtils, "@`")
__record_result__('test52', 'PASSING', result)

# Test 3090
# --- translated method: test3090 ---
result = oracle_escapeJava(StringEscapeUtils, "@`3KVNX")
__record_result__('test3090', 'PASSING', result)

# Test 2
# --- translated method: test2 ---
string0 = StringEscapeUtils.unescapeHtml(";_u>]q0gY$ED;LJ9a")
result = oracle_escapeJava(StringEscapeUtils, "KVE%g]3G=yzg-#5$u%")
__record_result__('test2', 'PASSING', result)

# Test 4469
# --- translated method: test4469 ---
string0 = StringEscapeUtils.escapeJava("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP")
result = oracle_escapeJava(StringEscapeUtils, "`\\\"0t\\/&k +14NP")
__record_result__('test4469', 'PASSING', result)

# Test 478
# --- translated method: test478 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('T'))
string0 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeSql("YdF#=Epy")
stringEscapeUtils0 = StringEscapeUtils()
string2 = StringEscapeUtils.unescapeHtml("")
string3 = "\\u0"
string4 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeXml(string3)
stringWriter2 = StringWriter(13)
StringEscapeUtils.escapeJava(JObject(stringWriter2, JClass("java.io.Writer")), "")
result = oracle_escapeJava(StringEscapeUtils, "[r?yl")
__record_result__('test478', 'PASSING', result)

# Test 8
# --- translated method: test8 ---
stringWriter0 = StringWriter()
result = oracle_escapeJava(StringEscapeUtils, "GD%<~MS_`a*(}b{@oW")
__record_result__('test8', 'PASSING', result)

# Test 20872
# --- translated method: test20872 ---
string0 = ""
string1 = StringEscapeUtils.escapeJava("")
result = oracle_escapeJava(StringEscapeUtils, "org.apache.commons.lang.StringEscapeUtils")
__record_result__('test20872', 'PASSING', result)

# Test 867
# --- translated method: test867 ---
result = oracle_escapeJava(StringEscapeUtils, "8k*'F4IdqWm-s")
__record_result__('test867', 'PASSING', result)

# Test 76
# --- translated method: test76_dup1 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeHtml("uwjUe?`0.$2Jg,v")
string2 = StringEscapeUtils.escapeSql(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeSql(JObject(None, JClass("java.lang.String")))
string4 = None
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test76', 'PASSING', result)

# Test 8
# --- translated method: test8_dup1 ---
stringWriter0 = StringWriter(92)
string0 = ""
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test8', 'PASSING', result)

# Test 644
# --- translated method: test644 ---
string0 = StringEscapeUtils.escapeJavaScript("Khd4um @5Ab6|$")
string1 = StringEscapeUtils.unescapeHtml("Khd4um @5Ab6|$")
string2 = StringEscapeUtils.unescapeJavaScript("")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test644', 'PASSING', result)

# Test 12
# --- translated method: test12 ---
result = oracle_escapeJava(StringEscapeUtils, "sup2")
__record_result__('test12', 'PASSING', result)

# Test 8
# --- translated method: test8_dup2 ---
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test8', 'PASSING', result)

# Test 17876
# --- translated method: test17876 ---
result = oracle_escapeJava(StringEscapeUtils, "&ckgG#0pXXzf9[ux")
__record_result__('test17876', 'PASSING', result)

# Test 28
# --- translated method: test28 ---
string0 = "szlig"
string1 = StringEscapeUtils.escapeCsv("szlig")
string2 = "'|Hf6UFPW@|(\""
result = oracle_escapeJava(StringEscapeUtils, "'|Hf6UFPW@|(\"")
__record_result__('test28', 'PASSING', result)

# Test 28
# --- translated method: test28 ---
string0 = "szlig"
string1 = StringEscapeUtils.escapeCsv("szlig")
string2 = "'|Hf6UFPW@|(\""
result = oracle_escapeJava(StringEscapeUtils, "'|Hf6UFPW@|(\"")
__record_result__('test28', 'PASSING', result)

# Test 779
# --- translated method: test779 ---
result = oracle_escapeJava(StringEscapeUtils, "deg")
__record_result__('test779', 'PASSING', result)

# Test 3959
# --- translated method: test3959 ---
string0 = " \t\r\n\b"
result = oracle_escapeJava(StringEscapeUtils, " \t\r\n\b")
__record_result__('test3959', 'PASSING', result)

# Test 28
# --- translated method: test28_dup1 ---
string0 = "pG_\\q \""
string1 = StringEscapeUtils.unescapeCsv("pG_q \"")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test28', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
string0 = "239"
string1 = StringEscapeUtils.escapeJavaScript("239")
string2 = StringEscapeUtils.escapeXml("")
result = oracle_escapeJava(StringEscapeUtils, "239")
__record_result__('test6', 'PASSING', result)

# Test 52
# --- translated method: test52_dup2 ---
string0 = ",p# "
result = oracle_escapeJava(StringEscapeUtils, ",p# ")
__record_result__('test52', 'PASSING', result)

# Test 8
# --- translated method: test8_dup3 ---
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test8', 'PASSING', result)

# Test 18978
# --- translated method: test18978 ---
string0 = StringEscapeUtils.unescapeHtml("<iG")
string1 = StringEscapeUtils.unescapeJava("<iG")
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
string4 = StringEscapeUtils.escapeJavaScript("V_ :0(")
string5 = StringEscapeUtils.unescapeCsv("934")
string6 = StringEscapeUtils.escapeCsv("934")
string7 = StringEscapeUtils.unescapeCsv("<iG")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test18978', 'PASSING', result)

# Test 1283
# --- translated method: test1283 ---
string0 = StringEscapeUtils.escapeSql("A1-O5.ccmyD3rn;5.")
string1 = StringEscapeUtils.escapeJava("")
string2 = StringEscapeUtils.escapeJava("A1-O5.ccmyD3rn;5.")
string3 = "~f.SESU fdt1\\q<K0^"
string4 = StringEscapeUtils.escapeJava("~f.SESU fdt1q<K0^")
stringEscapeUtils0 = StringEscapeUtils()
result = oracle_escapeJava(StringEscapeUtils, "A1-O5.ccmyD3rn;5.")
__record_result__('test1283', 'PASSING', result)

# Test 2966
# --- translated method: test2966 ---
stringEscapeUtils0 = StringEscapeUtils()
string0 = StringEscapeUtils.escapeJavaScript("c0RwVD(&:3*vu_Jy,Q")
string1 = StringEscapeUtils.escapeJava("c0RwVD(&:3*vu_Jy,Q")
result = oracle_escapeJava(StringEscapeUtils, "c0RwVD(&:3*vu_Jy,Q")
__record_result__('test2966', 'PASSING', result)

# Test 8
# --- translated method: test8_dup4 ---
string0 = StringEscapeUtils.escapeSql("mu")
string1 = StringEscapeUtils.escapeHtml("mu")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test8', 'PASSING', result)

# Test 2
# --- translated method: test2_dup1 ---
result = oracle_escapeJava(StringEscapeUtils, "-IQ&?ZOQa:4 zMFS")
__record_result__('test2', 'PASSING', result)

# Test 34
# --- translated method: test34 ---
string0 = "s>cJx"
result = oracle_escapeJava(StringEscapeUtils, "s>cJx")
__record_result__('test34', 'PASSING', result)

# Test 1243
# --- translated method: test1243 ---
string0 = "s(."
string1 = StringEscapeUtils.escapeSql("s(.")
string2 = StringEscapeUtils.escapeJavaScript("s(.")
result = oracle_escapeJava(StringEscapeUtils, "s(.")
__record_result__('test1243', 'PASSING', result)

# Test 15906
# --- translated method: test15906 ---
result = oracle_escapeJava(StringEscapeUtils, "&+ctR`")
__record_result__('test15906', 'PASSING', result)

# Test 11085
# --- translated method: test11085 ---
string0 = StringEscapeUtils.escapeCsv("|fIeuV#&)i@TP>I")
string1 = StringEscapeUtils.unescapeHtml("|fIeuV#&)i@TP>I")
string2 = StringEscapeUtils.escapeJava("4M]-wUL=!")
string3 = StringEscapeUtils.escapeJava("/")
string4 = StringEscapeUtils.unescapeCsv("t#I:6/xS8)cM.NGe")
string5 = StringEscapeUtils.unescapeCsv("tilde")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test11085', 'PASSING', result)

# Test 22
# --- translated method: test22 ---
string0 = StringEscapeUtils.escapeJavaScript("8746")
result = oracle_escapeJava(StringEscapeUtils, "8746")
__record_result__('test22', 'PASSING', result)

# Test 6
# --- translated method: test6_dup2 ---
string0 = ""
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test6', 'PASSING', result)

# Test 42
# --- translated method: test42 ---
string0 = StringEscapeUtils.escapeJavaScript("")
string1 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string2 = "c-atwO;hHf?xA34X\\"
string3 = StringEscapeUtils.escapeSql("c-atwO;hHf?xA34X")
string4 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
result = oracle_escapeJava(StringEscapeUtils, "c-atwO;hHf?xA34X")
__record_result__('test42', 'PASSING', result)

# Test 16573
# --- translated method: test16573 ---
string0 = "\\u00"
string1 = StringEscapeUtils.unescapeXml(string0)
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test16573', 'PASSING', result)

# Test 4382
# --- translated method: test4382 ---
string0 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJavaScript(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.unescapeHtml(JObject(None, JClass("java.lang.String")))
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test4382', 'PASSING', result)

# Test 957
# --- translated method: test957 ---
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test957', 'PASSING', result)

# Test 22
# --- translated method: test22_dup1 ---
string0 = StringEscapeUtils.unescapeCsv("GpIvb")
string1 = StringEscapeUtils.unescapeJavaScript("FxSEr%a%226'C3^L9bO")
string2 = StringEscapeUtils.unescapeCsv("FxSEr%a%226'C3^L9bO")
string3 = "spades"
string4 = StringEscapeUtils.unescapeCsv("spades")
result = oracle_escapeJava(StringEscapeUtils, "FxSEr%a%226'C3^L9bO")
__record_result__('test22', 'PASSING', result)

# Test 2
# --- translated method: test2_dup2 ---
stringWriter0 = StringWriter()
string0 = "defects4j.instrumentation.enabled"
result = oracle_escapeJava(StringEscapeUtils, "defects4j.instrumentation.enabled")
__record_result__('test2', 'PASSING', result)

# Test 1769
# --- translated method: test1769 ---
result = oracle_escapeJava(StringEscapeUtils, "^")
__record_result__('test1769', 'PASSING', result)

# Test 18
# --- translated method: test18 ---
string0 = "\\u00"
result = oracle_escapeJava(StringEscapeUtils, string0)
__record_result__('test18', 'PASSING', result)

# Test 4
# --- translated method: test4_dup1 ---
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test4', 'PASSING', result)

# Test 64
# --- translated method: test64 ---
string0 = StringEscapeUtils.unescapeHtml("")
string1 = StringEscapeUtils.escapeJava("")
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test64', 'PASSING', result)

# Test 8
# --- translated method: test8_dup5 ---
string0 = "2@loqz'Bw8y]TD("
result = oracle_escapeJava(StringEscapeUtils, "2@loqz'Bw8y]TD(")
__record_result__('test8', 'PASSING', result)

# Test 569
# --- translated method: test569 ---
string0 = StringEscapeUtils.unescapeCsv("")
stringEscapeUtils0 = StringEscapeUtils()
string1 = StringEscapeUtils.escapeJava("BVc.d?q `:*")
string2 = StringEscapeUtils.escapeSql("x+Zu@efW~EA1#")
stringEscapeUtils1 = StringEscapeUtils()
string3 = StringEscapeUtils.unescapeJavaScript("BVc.d?q `:*")
string4 = StringEscapeUtils.unescapeXml("BVc.d?q `:*")
result = oracle_escapeJava(StringEscapeUtils, "BVc.d?q `:*")
__record_result__('test569', 'PASSING', result)

# Test 60
# --- translated method: test60 ---
string0 = "'"
string1 = StringEscapeUtils.escapeSql("'")
string2 = StringEscapeUtils.escapeJava("''")
result = oracle_escapeJava(StringEscapeUtils, "[Defects4J_BugReport_Violation]")
__record_result__('test60', 'PASSING', result)

# Test 1053
# --- translated method: test1053 ---
result = oracle_escapeJava(StringEscapeUtils, "E")
__record_result__('test1053', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
string0 = " qpS"
result = oracle_escapeJava(StringEscapeUtils, " qpS")
__record_result__('test6', 'PASSING', result)

# Test 6
# --- translated method: test6_dup3 ---
string0 = " qpS"
result = oracle_escapeJava(StringEscapeUtils, " qpS")
__record_result__('test6', 'PASSING', result)

# Test 14572
# --- translated method: test14572 ---
string0 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test14572', 'PASSING', result)

# Test 14594
# --- translated method: test14594 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeXml(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test14594', 'PASSING', result)

# Test 10842
# --- translated method: test10842 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string3 = StringEscapeUtils.escapeXml(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test10842', 'PASSING', result)

# Test 13146
# --- translated method: test13146 ---
string0 = "defects4j.instrumentation.enabled"
string1 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled")
result = oracle_escapeJava(StringEscapeUtils, "defects4j.instrumentation.enabled")
__record_result__('test13146', 'PASSING', result)

# Test 96
# --- translated method: test96 ---
result = oracle_escapeJava(StringEscapeUtils, "r'WE=6>|8PU66]e2")
__record_result__('test96', 'PASSING', result)

# Test 6
# --- translated method: test6_dup4 ---
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test6', 'PASSING', result)

# Test 4
# --- translated method: test4_dup3 ---
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test4', 'PASSING', result)

# Test 4
# --- translated method: test4_dup4 ---
string0 = StringEscapeUtils.escapeXml("k~+z:")
string1 = "F2|a:/|xR#+^F8R"
string2 = StringEscapeUtils.unescapeHtml("F2|a:/|xR#+^F8R")
result = oracle_escapeJava(StringEscapeUtils, "=Y8uZ3^l&*1Fy")
__record_result__('test4', 'PASSING', result)

# Test 368
# --- translated method: test368 ---
string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA")
result = oracle_escapeJava(StringEscapeUtils, "m?D@HM)Hy kKgJfk'SA")
__record_result__('test368', 'PASSING', result)

# Test 62
# --- translated method: test62 ---
string0 = StringEscapeUtils.escapeXml("]%(qhXv&d%K[F43")
string1 = StringEscapeUtils.escapeJava("]%(qhXv&d%K[F43")
result = oracle_escapeJava(StringEscapeUtils, "]%(qhXv&d%K[F43")
__record_result__('test62', 'PASSING', result)

# Test 12
# --- translated method: test12_dup1 ---
string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA")
result = oracle_escapeJava(StringEscapeUtils, None)
__record_result__('test12', 'PASSING', result)

# Test 601
# --- translated method: test601 ---
string0 = "'S=?QK1>B"
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('='))
stringWriter1.flush()
int0 = 0
stringWriter2 = StringWriter()
result = oracle_escapeJava(StringEscapeUtils, "'S=?QK1>B")
__record_result__('test601', 'PASSING', result)

# Test 74
# --- translated method: test74 ---
stringWriter0 = StringWriter(3740)
stringWriter1 = stringWriter0.append(JChar(' '))
result = oracle_escapeJava(StringEscapeUtils, "prime")
__record_result__('test74', 'PASSING', result)

# Test 1535
# --- translated method: test1535 ---
stringWriter0 = StringWriter(0)
stringWriter0.write(",7,w[q0f5_")
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
stringWriter1 = StringWriter()
string1 = StringEscapeUtils.escapeHtml("-gN_j")
string2 = StringEscapeUtils.escapeJavaScript("/9S6D8h^4#opJ")
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "-gN_j")
string3 = ""
result = oracle_escapeJava(StringEscapeUtils, "")
__record_result__('test1535', 'PASSING', result)