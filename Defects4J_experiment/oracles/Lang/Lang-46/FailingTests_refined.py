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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 17469
# --- translated method: test17469 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.escapeJava("/")
string3 = StringEscapeUtils.unescapeHtml("/")
string4 = StringEscapeUtils.escapeJava("\\/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17469', 'FAILING', result)

# Test 17382
# --- translated method: test17382 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("")
string4 = "\\u0"
string5 = StringEscapeUtils.escapeJava(string4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17382', 'FAILING', result)

# Test 16966
# --- translated method: test16966 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.escapeJava("/")
string3 = StringEscapeUtils.escapeHtml("")
string4 = StringEscapeUtils.escapeJava("\\/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16966', 'FAILING', result)

# Test 15368
# --- translated method: test15368 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15368', 'FAILING', result)

# Test 14949
# --- translated method: test14949 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.escapeCsv("/")
string3 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test14949', 'FAILING', result)

# Test 17274
# --- translated method: test17274 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/eP")
__record_result__('test17274', 'FAILING', result)

# Test 16644
# --- translated method: test16644 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, " /U.")
__record_result__('test16644', 'FAILING', result)

# Test 17184
# --- translated method: test17184 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("N")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17184', 'FAILING', result)

# Test 15029
# --- translated method: test15029 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15029', 'FAILING', result)

# Test 16458
# --- translated method: test16458 ---
string0 = StringEscapeUtils.escapeHtml("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16458', 'FAILING', result)

# Test 17065
# --- translated method: test17065 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ")Y$)[/=4BkU3OZpSm")
__record_result__('test17065', 'FAILING', result)

# Test 17486
# --- translated method: test17486 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17486', 'FAILING', result)

# Test 16718
# --- translated method: test16718 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava("/")
string2 = StringEscapeUtils.escapeHtml("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16718', 'FAILING', result)

# Test 2864
# --- translated method: test2864 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJavaScript("I")
string2 = StringEscapeUtils.escapeJava("")
string3 = StringEscapeUtils.unescapeXml("dk/DiU_im yT")
string4 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "yPO0d/0$ANnQ")
__record_result__('test2864', 'FAILING', result)

# Test 2167
# --- translated method: test2167 ---
string0 = StringEscapeUtils.escapeJavaScript("AN*`?j*:xZ7KyM")
string1 = StringEscapeUtils.unescapeJava("AN*`?j*:xZ7KyM")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test2167', 'FAILING', result)

# Test 2348
# --- translated method: test2348 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "P0UtOv_/=U1")
__record_result__('test2348', 'FAILING', result)


# Test 2348
# --- translated method: test2348 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "P0UtOv_/=U1")
__record_result__('test2348', 'FAILING', result)

# Test 17786
# --- translated method: test17786 ---
string0 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17786', 'FAILING', result)

# Test 21368
# --- translated method: test21368 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/&7x$zY 'U")
__record_result__('test21368', 'FAILING', result)

# Test 21364
# --- translated method: test21364 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "JR2] gCP!/Ci*o\u0000")
__record_result__('test21364', 'FAILING', result)

# Test 21490
# --- translated method: test21490 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test21490', 'FAILING', result)

# Test 21755
# --- translated method: test21755 ---
string0 = StringEscapeUtils.escapeJavaScript("JR2] gP!/i*o\u0000")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "JR2] gP!/i*o\\0")
__record_result__('test21755', 'FAILING', result)

# Test 21758
# --- translated method: test21758 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "YS;!Y/w")
__record_result__('test21758', 'FAILING', result)

# Test 2750
# --- translated method: test2750 ---
string0 = StringEscapeUtils.escapeJavaScript("{x3}W/,.s")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "{x3}W/,.s")
__record_result__('test2750', 'FAILING', result)

# Test 2030
# --- translated method: test2030 ---
string0 = StringEscapeUtils.escapeJavaScript("xlEzF(/Z")
string1 = StringEscapeUtils.escapeXml("xlEzF(/Z")
string2 = StringEscapeUtils.escapeJava("x!b*iHl")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("x!b*iHl", JClass(CharSequence)))
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "defects4j.instrumentation.enabled")
stringEscapeUtils0 = StringEscapeUtils()
string3 = StringEscapeUtils.unescapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test2030', 'FAILING', result)

# Test 408
# --- translated method: test408 ---
string0 = StringEscapeUtils.unescapeXml("{x3}W/,.s")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "{x3}W/,.s")
__record_result__('test408', 'FAILING', result)

# Test 15505
# --- translated method: test15505 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D")
string2 = StringEscapeUtils.escapeJavaScript("org.apache.commons.lang.StringEscapeUtils")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15505', 'FAILING', result)

# Test 15473
# --- translated method: test15473 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15473', 'FAILING', result)

# Test 12492
# --- translated method: test12492 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "!0/l;}l;,~_>ETf^N")
__record_result__('test12492', 'FAILING', result)

# Test 14941
# --- translated method: test14941 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "o4}/ b+'x%*ghvig,n")
__record_result__('test14941', 'FAILING', result)

# Test 14285
# --- translated method: test14285 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "E3m%oV<F/!5g3")
__record_result__('test14285', 'FAILING', result)

# Test 12371
# --- translated method: test12371 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "Ox]wZ yq8p8/R*")
__record_result__('test12371', 'FAILING', result)

# Test 15173
# --- translated method: test15173 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "| J21S%Q=9QL=/d*J6")
__record_result__('test15173', 'FAILING', result)

# Test 15586
# --- translated method: test15586 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "~H/-xz")
__record_result__('test15586', 'FAILING', result)

# Test 14835
# --- translated method: test14835 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
stringWriter0 = StringWriter(102)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "~H/-xz")
__record_result__('test14835', 'FAILING', result)

# Test 14179
# --- translated method: test14179 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
string2 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test14179', 'FAILING', result)

# Test 15127
# --- translated method: test15127 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15127', 'FAILING', result)

# Test 15487
# --- translated method: test15487 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "Ox]wZ yq8p8/R*")
__record_result__('test15487', 'FAILING', result)

# Test 15117
# --- translated method: test15117 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ";MRA>/.pR9_)PT]F.")
__record_result__('test15117', 'FAILING', result)

# Test 14636
# --- translated method: test14636 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "!0/l;}l;,~_>ETf^N")
__record_result__('test14636', 'FAILING', result)

# Test 3713
# --- translated method: test3713 ---
string0 = StringEscapeUtils.unescapeXml("Igrave")
string1 = StringEscapeUtils.escapeJava("/DR")
string2 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT")
string3 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT")
string4 = StringEscapeUtils.escapeXml("Igrave")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/DR")
__record_result__('test3713', 'FAILING', result)

# Test 1509
# --- translated method: test1509 ---
string0 = StringEscapeUtils.unescapeJavaScript("7/B")
string1 = StringEscapeUtils.escapeSql("The Writer must not be None")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "7/B")
__record_result__('test1509', 'FAILING', result)

# Test 4913
# --- translated method: test4913 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/DR")
__record_result__('test4913', 'FAILING', result)

# Test 18438
# --- translated method: test18438 ---
string0 = StringEscapeUtils.unescapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test18438', 'FAILING', result)

# Test 17804
# --- translated method: test17804 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17804', 'FAILING', result)

# Test 17307
# --- translated method: test17307 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test17307', 'FAILING', result)

# Test 16514
# --- translated method: test16514 ---
string0 = StringEscapeUtils.unescapeXml("")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16514', 'FAILING', result)

# Test 18971
# --- translated method: test18971 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJavaScript("")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter0.append(JObject("", JClass(CharSequence)))
stringWriter2.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "&a\\3/<x*;?3")
__record_result__('test18971', 'FAILING', result)

# Test 15111
# --- translated method: test15111 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter1.append(JObject("", JClass(CharSequence)))
stringWriter1.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "8V8/6MgF|5t5=!h")
__record_result__('test15111', 'FAILING', result)

# Test 14739
# --- translated method: test14739 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("/", JClass(CharSequence)))
stringWriter2 = stringWriter1.append(JObject("/", JClass(CharSequence)))
stringWriter1.close()
stringWriter2.close()
stringWriter2.write("/")
string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J")
string1 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test14739', 'FAILING', result)

# Test 6821
# --- translated method: test6821 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter1.append(JObject("", JClass(CharSequence)))
stringWriter1.write("8V8/6MgF|5t5=!h")
stringWriter2.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "8V8/6MgF|5t5=!h")
__record_result__('test6821', 'FAILING', result)

# Test 14269
# --- translated method: test14269 ---
string0 = StringEscapeUtils.escapeJava("")
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("", JClass(CharSequence)))
stringWriter0.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "8V8/6MgF|5t5=!h")
__record_result__('test14269', 'FAILING', result)

# Test 16390
# --- translated method: test16390 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("/", JClass(CharSequence)))
stringWriter2 = stringWriter1.append(JObject("/", JClass(CharSequence)))
charArray0 = JArray(JChar)(9)
charArray0[0] = 'M'
charArray0[1] = 'g'
charArray0[2] = 'U'
charArray0[3] = '<'
charArray0[4] = '0'
charArray0[5] = 'o'
stringWriter0.write(charArray0)
stringWriter1.close()
stringWriter0.write(12)
stringWriter2.close()
stringWriter2.write("/")
string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J")
string1 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16390', 'FAILING', result)

# Test 18927
# --- translated method: test18927 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test18927', 'FAILING', result)

# Test 6641
# --- translated method: test6641 ---
stringWriter0 = StringWriter()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "k-x-a\"3?E@Po/ex")
stringEscapeUtils0 = StringEscapeUtils()
string0 = StringEscapeUtils.unescapeJavaScript("iCd>")
string1 = StringEscapeUtils.escapeSql("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "k-x-a\"3?E@Po/ex")
__record_result__('test6641', 'FAILING', result)

# Test 2108
# --- translated method: test2108 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter(107)
stringWriter1.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "8V8/6MgF|5t5=!h")
__record_result__('test2108', 'FAILING', result)

# Test 1104
# --- translated method: test1104 ---
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("y*ec ,YzS*S&8SL")
stringEscapeUtils1 = StringEscapeUtils()
string1 = StringEscapeUtils.unescapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
stringWriter1 = stringWriter0.append(JChar('g'))
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
stringEscapeUtils2 = StringEscapeUtils()
StringEscapeUtils.unescapeXml(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), "(hw;]|(b(%~IpJa")
charArray0 = JArray(JChar)(2)
charArray0[0] = ''
charArray0[1] = 'g'
stringWriter0.write(charArray0)
string3 = StringEscapeUtils.escapeJava(".Xu(DQ>I5Z")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test1104', 'FAILING', result)

# Test 298
# --- translated method: test298 ---
string0 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
StringEscapeUtils.unescapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "k-x-a\"3?E@Po/ex")
string1 = StringEscapeUtils.escapeHtml("y[")
string2 = StringEscapeUtils.escapeJavaScript("y[")
string3 = "\\u0"
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "ykmJxmG5=(;/c")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "")
charArray0 = JArray(JChar)(9)
charArray0[0] = 'Z'
charArray0[1] = '1'
charArray0[2] = ')'
charArray0[3] = '\"'
charArray0[4] = ''
charArray0[5] = '8'
charArray0[6] = 'r'
charArray0[7] = '\''
stringWriter0.write(charArray0)
string4 = StringEscapeUtils.escapeJava(string3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "k-x-a\"3?E@Po/ex")
__record_result__('test298', 'FAILING', result)

# Test 1650
# --- translated method: test1650 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "b+`/x.\"zK0X")
__record_result__('test1650', 'FAILING', result)

# Test 14151
# --- translated method: test14151 ---
string0 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "_5X//MYN")
__record_result__('test14151', 'FAILING', result)

# Test 14945
# --- translated method: test14945 ---
string0 = StringEscapeUtils.escapeJava("`\"0t/&k +T14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +T14NP")
__record_result__('test14945', 'FAILING', result)

# Test 13981
# --- translated method: test13981 ---
string0 = StringEscapeUtils.unescapeJavaScript("y`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("y`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("y`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "y`\"0t/&k +14NP")
__record_result__('test13981', 'FAILING', result)

# Test 14611
# --- translated method: test14611 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ".jkwO8P(#)/\"jl=8x")
__record_result__('test14611', 'FAILING', result)

# Test 14327
# --- translated method: test14327 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "@6%Dl{\".7;=9/l")
__record_result__('test14327', 'FAILING', result)

# Test 14973
# --- translated method: test14973 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/6>D{\".7N=9?l")
__record_result__('test14973', 'FAILING', result)

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/6>Dl{\".N=9/")
__record_result__('test15311', 'FAILING', result)

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15218', 'FAILING', result)

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ".jRkwO8P(#)/\"jl=8x")
__record_result__('test13876', 'FAILING', result)

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test5102', 'FAILING', result)

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append(JChar('d'))
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append(JChar('_'))
stringWriter4 = stringWriter2.append(JChar('d'))
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append(JChar('`'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test4741', 'FAILING', result)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('9'))
stringWriter2 = stringWriter0.append(JChar('9'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test1838', 'FAILING', result)

# Test 14973
# --- translated method: test14973 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/6>D{\".7N=9?l")
__record_result__('test14973', 'FAILING', result)

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/6>Dl{\".N=9/")
__record_result__('test15311', 'FAILING', result)

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15218', 'FAILING', result)

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ".jRkwO8P(#)/\"jl=8x")
__record_result__('test13876', 'FAILING', result)

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test5102', 'FAILING', result)

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append(JChar('d'))
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append(JChar('_'))
stringWriter4 = stringWriter2.append(JChar('d'))
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append(JChar('`'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test4741', 'FAILING', result)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('9'))
stringWriter2 = stringWriter0.append(JChar('9'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test1838', 'FAILING', result)

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/6>Dl{\".N=9/")
__record_result__('test15311', 'FAILING', result)

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15218', 'FAILING', result)

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ".jRkwO8P(#)/\"jl=8x")
__record_result__('test13876', 'FAILING', result)

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test5102', 'FAILING', result)

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append(JChar('d'))
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append(JChar('_'))
stringWriter4 = stringWriter2.append(JChar('d'))
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append(JChar('`'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test4741', 'FAILING', result)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('9'))
stringWriter2 = stringWriter0.append(JChar('9'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test1838', 'FAILING', result)


# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test15218', 'FAILING', result)

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, ".jRkwO8P(#)/\"jl=8x")
__record_result__('test13876', 'FAILING', result)

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test5102', 'FAILING', result)

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append(JChar('d'))
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append(JChar('_'))
stringWriter4 = stringWriter2.append(JChar('d'))
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append(JChar('`'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test4741', 'FAILING', result)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JChar('9'))
stringWriter2 = stringWriter0.append(JChar('9'))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test1838', 'FAILING', result)

# Test 2683
# --- translated method: test2683 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "`\"0t/&k +14NP")
__record_result__('test2683', 'FAILING', result)

# Test 13635
# --- translated method: test13635 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/b1+! &p7{2S")
__record_result__('test13635', 'FAILING', result)

# Test 13351
# --- translated method: test13351 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "g/rU.1}fCDD+zK7 /`")
__record_result__('test13351', 'FAILING', result)

# Test 11561
# --- translated method: test11561 ---
string0 = StringEscapeUtils.escapeXml("")
string1 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter(1581)
stringWriter1 = stringWriter0.append(JChar('~'))
StringEscapeUtils.escapeXml(JObject(stringWriter1, JClass("java.io.Writer")), "")
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test11561', 'FAILING', result)

# Test 12408
# --- translated method: test12408 ---
string0 = StringEscapeUtils.escapeJava("/")
stringWriter0 = StringWriter(15)
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test12408', 'FAILING', result)

# Test 13358
# --- translated method: test13358 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test13358', 'FAILING', result)

# Test 11117
# --- translated method: test11117 ---
string0 = StringEscapeUtils.escapeJava("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test11117', 'FAILING', result)

# Test 13538
# --- translated method: test13538 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "e~xv/N_4k%z&f6")
__record_result__('test13538', 'FAILING', result)

# Test 1074
# --- translated method: test1074 ---
stringWriter0 = StringWriter()
stringWriter0.flush()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "cyF|]b:A|/VQ.cTvH}'")
__record_result__('test1074', 'FAILING', result)

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "cyF|]b:A|/VQ.cTvH}'")
__record_result__('test3461', 'FAILING', result)

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "cyF|]b:A|/VQ.cTvH}'")
__record_result__('test3461', 'FAILING', result)

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "cyF|]b:A|/VQ.cTvH}'")
__record_result__('test3461', 'FAILING', result)

# Test 20976
# --- translated method: test20976 ---
string0 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test20976', 'FAILING', result)

# Test 14557
# --- translated method: test14557 ---
string0 = StringEscapeUtils.escapeJavaScript("M/-fx.3]D_d\"J;")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "M/-fx.3]D_d\"J;")
__record_result__('test14557', 'FAILING', result)

# Test 20454
# --- translated method: test20454 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "IR8CmB.q!'kn,/")
__record_result__('test20454', 'FAILING', result)

# Test 16408
# --- translated method: test16408 ---
string0 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test16408', 'FAILING', result)

# Test 20824
# --- translated method: test20824 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test20824', 'FAILING', result)

# Test 20277
# --- translated method: test20277 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "ZcVa/9Nq40Hev^0t")
__record_result__('test20277', 'FAILING', result)

# Test 20869
# --- translated method: test20869 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "IR8CmB.q'kn,'/")
__record_result__('test20869', 'FAILING', result)

# Test 9189
# --- translated method: test9189 ---
string0 = StringEscapeUtils.escapeJavaScript("4/UGJo#hO6_gs2*R")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "4/UGJo#hO6_gs2*R")
__record_result__('test9189', 'FAILING', result)

# Test 20141
# --- translated method: test20141 ---
string0 = StringEscapeUtils.escapeJava("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "/")
__record_result__('test20141', 'FAILING', result)

# Test 20261
# --- translated method: test20261 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
string2 = StringEscapeUtils.escapeJava("2 Ve$\"2ev]e(")
string3 = StringEscapeUtils.escapeJava("_iDQ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_escapeJava(StringEscapeUtils, "Q1WGi)}/oR^2V0")
__record_result__('test20261', 'FAILING', result)
