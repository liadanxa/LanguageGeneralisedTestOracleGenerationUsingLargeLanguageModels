import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-45b-bundle"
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
from org.apache.commons.lang import WordUtils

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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 15821
# --- translated method: test15821 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test15821', 'FAILING', result)

# Test 15685
# --- translated method: test15685 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 4230, (-468), "v/3j")
__record_result__('test15685', 'FAILING', result)

# Test 15229
# --- translated method: test15229 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('\u0092')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test15229', 'FAILING', result)

# Test 14988
# --- translated method: test14988 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "m1)r<", 948, 3406, "")
__record_result__('test14988', 'FAILING', result)

# Test 13877
# --- translated method: test13877 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test13877', 'FAILING', result)

# Test 11953
# --- translated method: test11953 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 4230, (-468), "v/3j")
__record_result__('test11953', 'FAILING', result)

# Test 10212
# --- translated method: test10212 ---
charArray0 = JArray(JChar)(5)
charArray0[1] = JChar('\u0000')
string0 = WordUtils.capitalizeFully("2%+(zP^")
string1 = WordUtils.abbreviate("", 2883, 1860, "")
string2 = WordUtils.abbreviate(" ", (-967), 0, "java.endorsed.dirs")
string3 = WordUtils.capitalize("", charArray0)
string4 = WordUtils.capitalize("2%+(zP^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "org.apache.commons.lang.WordUtils", 1860, 1860, "=L<[0")
__record_result__('test10212', 'FAILING', result)

# Test 15385
# --- translated method: test15385 ---
charArray0 = JArray(JChar)(4)
string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 13, (-2), "l30?<Fn;\"G/40 \u0000T")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", 1315, 693, "l30?<Fn;\"G/40 \u0000T")
__record_result__('test15385', 'FAILING', result)

# Test 9671
# --- translated method: test9671 ---
string0 = WordUtils.abbreviate("kbxEIN-", 1, 1, "T_9+")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "kbxEIN-", 28, 28, "T_9+")
__record_result__('test9671', 'FAILING', result)

# Test 16552
# --- translated method: test16552 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 10, 10, " ")
__record_result__('test16552', 'FAILING', result)

# Test 16335
# --- translated method: test16335 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-1609), 75, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 32, 75, "Z,@=]syY^&ec")
__record_result__('test16335', 'FAILING', result)

# Test 1328
# --- translated method: test1328 ---
int0 = 0
string0 = WordUtils.wrap(" ", 0, " ", True)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -379
result = oracle_abbreviate(WordUtils, " ", (-379), (-379), " ")
__record_result__('test1328', 'FAILING', result)

# Test 54
# --- translated method: test54 ---
string0 = WordUtils.wrap("", 2455)
string1 = WordUtils.uncapitalize("AP$^>F24'")
string2 = WordUtils.abbreviate("aP$^>F24'", 0, 0, "AP$^>F24'")
string3 = WordUtils.abbreviate("HP-UX", 0, 0, "x(Ft]kW")
string4 = WordUtils.capitalize("HP-UX")
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.wrap("", 2, "5;E,cBpFl.(5Br|J%!", True)
string7 = WordUtils.uncapitalize("OUSdgVGYE|8a^o,sD:`")
string8 = WordUtils.wrap("aP$^>F24'", (-892))
string9 = WordUtils.wrap("", 0)
string10 = WordUtils.capitalize("x(Ft]kW")
string11 = WordUtils.uncapitalize("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "java.version", 2455, 0, "x(Ft]kW")
__record_result__('test54', 'FAILING', result)

# Test 38
# --- translated method: test38 ---
int0 = 0
string0 = WordUtils.wrap(" ", 0, " ", True)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -379
result = oracle_abbreviate(WordUtils, " ", (-379), (-2724), " ")
__record_result__('test38', 'FAILING', result)

# Test 2
# --- translated method: test2 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test2', 'FAILING', result)

# Test 16
# --- translated method: test16 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "kbIN-", 2888, 2888, "kbIN-")
__record_result__('test16', 'FAILING', result)

# Test 311
# --- translated method: test311 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "kbxEIN-", 2883, 2883, "kbxEIN-")
__record_result__('test311', 'FAILING', result)

# Test 16
# --- translated method: test16 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "kbIN-", 2888, 2888, "kbIN-")
__record_result__('test16', 'FAILING', result)

# Test 311
# --- translated method: test311 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "kbxEIN-", 2883, 2883, "kbxEIN-")
__record_result__('test311', 'FAILING', result)

# Test 20173
# --- translated method: test20173 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("Minimum abbreviation width with offset is 7", 15, 113, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.swapCase("l30?sFn)\"G/40v/3j")
string3 = WordUtils.initials("4z8M&w}lKGb[")
charArray0 = JArray(JChar)(7)
string4 = WordUtils.uncapitalize("", charArray0)
string5 = WordUtils.capitalize(")c-yN<Qi|2", charArray0)
string6 = WordUtils.abbreviate("", 1627, 14, "-v$(C!c4 6)XM(@VE")
string7 = WordUtils.initials("")
string8 = WordUtils.uncapitalize(")c-yN<Qi|2", charArray0)
string9 = WordUtils.wrap("1.6", (-1917), "", False)
string10 = WordUtils.initials("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "-hx~", 16, 11, "")
__record_result__('test20173', 'FAILING', result)

# Test 19810
# --- translated method: test19810 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test19810', 'FAILING', result)

# Test 20011
# --- translated method: test20011 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test20011', 'FAILING', result)


# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 1849
# --- translated method: test1849 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 4230, (-468), "v/3j")
__record_result__('test1849', 'FAILING', result)

# Test 26812
# --- translated method: test26812 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 0, 0, " ")
string4 = WordUtils.abbreviate("", 0, 0, " ")
string5 = WordUtils.abbreviate(" ", (-13), 2, "0|Ki5")
string6 = WordUtils.capitalize("")
string7 = WordUtils.capitalizeFully("")
string8 = WordUtils.abbreviate("", (-1), (-205), "8*WpcYl jXcu=4b1(")
string9 = WordUtils.wrap("", 32, "", True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "@'N6efuByd1", 256, (-2391), "")
__record_result__('test26812', 'FAILING', result)

# Test 26721
# --- translated method: test26721 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 14, 2, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 2, 14, "")
__record_result__('test26721', 'FAILING', result)

# Test 26701
# --- translated method: test26701 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 0, (-2123), " ")
string4 = WordUtils.abbreviate("", (-2123), 0, " ")
string5 = WordUtils.initials("")
string6 = WordUtils.abbreviate("", (-2123), (-2123), "line.separator")
string7 = WordUtils.capitalize("")
string8 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v.J", 51, 0, " ")
__record_result__('test26701', 'FAILING', result)

# Test 26695
# --- translated method: test26695 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("defects4j.instrumentation.enabled", (-1), 256, "iFC")
string2 = WordUtils.wrap("CD", 5)
string3 = WordUtils.abbreviate("", 1152, 1152, "CD")
string4 = WordUtils.abbreviate("", (-1), 1924, "D3aY&")
wordUtils0 = WordUtils()
charArray0 = JArray(JChar)(0)
string5 = WordUtils.initials("", charArray0)
string6 = WordUtils.capitalizeFully(JObject(None, JClass("java.lang.String")))
charArray1 = JArray(JChar)(3)
charArray1[0] = JChar('Y')
charArray1[1] = JChar('!')
charArray1[2] = JChar('a')
string7 = WordUtils.capitalizeFully("", charArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40v/3j", 4310, 1307, "")
__record_result__('test26695', 'FAILING', result)

# Test 26266
# --- translated method: test26266 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 0, (-2123), " ")
string4 = WordUtils.initials("")
string5 = WordUtils.wrap("[", 0, "", False)
string6 = WordUtils.capitalize("org.apache.commons.lang.WordUtils")
string7 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 48, 16, "")
string8 = WordUtils.capitalize("")
string9 = WordUtils.capitalizeFully("")
string10 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 51, "")
string11 = WordUtils.wrap("java.specification.name", 11, "4Gw", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "java.runtime.version", 48, (-2123), " ")
__record_result__('test26266', 'FAILING', result)

# Test 21158
# --- translated method: test21158 ---
string0 = WordUtils.capitalizeFully("")
charArray0 = JArray(JChar)(6)
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 0, (-2123), " ")
string4 = WordUtils.abbreviate("", (-2123), 0, " ")
string5 = WordUtils.abbreviate("", (-797), 0, "")
string6 = WordUtils.abbreviate("NP_O#vu)zLp", (-2123), 2, "")
string7 = WordUtils.initials("")
string8 = WordUtils.abbreviate("", 1, (-2013), "[")
string9 = WordUtils.swapCase(" ")
string10 = WordUtils.initials("", charArray0)
string11 = WordUtils.abbreviate("NP_O#vu)zLp", 0, (-1), "%")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "java.vm.name", 88, 731, "")
__record_result__('test21158', 'FAILING', result)

# Test 18901
# --- translated method: test18901 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("defects4j.instrumentation.enabled", (-1), 256, "iF51")
string2 = WordUtils.abbreviate("", 256, 5, "defects4j.instrumentation.enabled")
string3 = WordUtils.abbreviate("", 1152, 1152, "")
string4 = WordUtils.abbreviate(" ", (-1), (-1), "")
string5 = WordUtils.capitalize("")
string6 = WordUtils.capitalizeFully("iF51")
string7 = WordUtils.abbreviate("If51", (-1), (-1), "")
string8 = WordUtils.abbreviate("", (-439), 913, "If51")
string9 = WordUtils.wrap("", 5, "If51", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "1.6", 5, (-1), "Q16[")
__record_result__('test18901', 'FAILING', result)

# Test 18878
# --- translated method: test18878 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 37, (-2123), " ")
string4 = WordUtils.abbreviate("", (-2123), 37, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 1065, 1203, "")
__record_result__('test18878', 'FAILING', result)

# Test 470
# --- translated method: test470 ---
charArray0 = JArray(JChar)(2)
charArray0[0] = JChar('>')
charArray0[1] = JChar('>')
string0 = WordUtils.capitalizeFully("Irix", charArray0)
wordUtils0 = WordUtils()
string1 = WordUtils.capitalizeFully(JObject(None, JClass("java.lang.String")), charArray0)
string2 = WordUtils.initials(JObject(None, JClass("java.lang.String")), JObject(None, JArray(JChar)))
string3 = WordUtils.abbreviate("Irix", 0, 0, "U,M00H=p!y,2?%6[At")
string4 = WordUtils.wrap("cj+o%]P9|* w ", 1492, "Irix", True)
string5 = WordUtils.capitalizeFully("Irix", charArray0)
string6 = WordUtils.capitalize("Irix", charArray0)
string7 = WordUtils.abbreviate("cj+o%]P9|* w ", 2, (-1061), JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "U,M00H=p!y,2?%6[At", 1492, 1492, "WsL73Y!C+r;")
__record_result__('test470', 'FAILING', result)

# Test 274
# --- translated method: test274 ---
charArray0 = JArray(JChar)(4)
string0 = WordUtils.capitalizeFully("", charArray0)
string1 = WordUtils.wrap("", 145)
charArray1 = JArray(JChar)(9)
charArray1[0] = JChar('K')
charArray1[1] = JChar('y')
charArray1[2] = JChar('-')
charArray1[3] = JChar('y')
charArray1[4] = JChar('`')
charArray1[5] = JChar('S')
charArray1[6] = JChar('S')
charArray1[7] = JChar('y')
charArray1[8] = JChar('S')
string2 = WordUtils.initials(JObject(None, JClass("java.lang.String")), charArray1)
string3 = WordUtils.swapCase("")
string4 = WordUtils.initials("6NIn-8YtVc^e:v7 L", charArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "^I7pqpSx{JZ$r-C", 145, (-1), JObject(None, JClass("java.lang.String")))
__record_result__('test274', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 18
# --- translated method: test18 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('')
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils")
string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0)
string3 = WordUtils.swapCase(JObject(None, JClass("java.lang.String")))
string4 = WordUtils.abbreviate("java.endorsed.dirs", 4, 4, "java.endorsed.dirs")
string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0)
string6 = WordUtils.initials("EptD4#0}1&7Dv/3j")
string7 = WordUtils.abbreviate("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs")
string8 = WordUtils.capitalize(" ", charArray0)
string9 = WordUtils.capitalize("javajava.endorsed.dirs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 64, (-2943), "javajava.endorsed.dirs")
__record_result__('test18', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 24
# --- translated method: test24_dup1 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup1 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 19622
# --- translated method: test19622 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
#string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
wordUtils0 = WordUtils()
wordUtils1 = WordUtils()
string1 = WordUtils.wrap("YejBzj]Ay$ferF[7", 111)
string2 = WordUtils.wrap("w@_U0t2vWAQ'u4P_.", 390, "ssQWaM6wI", True)
string3 = WordUtils.abbreviate("", 4, 4, "")
string4 = WordUtils.abbreviate("", 182, 6, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "java.vendor.url", 182, 4, "")
__record_result__('test19622', 'FAILING', result)

# Test 20278
# --- translated method: test20278 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate("`^%HlE[", 2, 1245, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "`^%HlE[", 1195, 1195, "`^%HlE[")
__record_result__('test20278', 'FAILING', result)

# Test 20230
# --- translated method: test20230 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
charArray0 = JArray(JChar)(7)
charArray0[0] = JChar('$')
charArray0[1] = JChar('j')
charArray0[2] = JChar('j')
charArray0[3] = JChar('$')
charArray0[4] = JChar('3')
charArray0[5] = JChar('j')
charArray0[6] = JChar('7')
string2 = WordUtils.initials("", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40v/3j", 1245, 2, "k ohx5h?#1-\"Xq")
__record_result__('test20230', 'FAILING', result)

# Test 20035
# --- translated method: test20035 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ")
string2 = WordUtils.swapCase("")
string3 = WordUtils.uncapitalize("")
string4 = WordUtils.initials("", JObject(None, JArray(JChar)))
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.capitalize("", JObject(None, JArray(JChar)))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "jr", 1178, 2, "")
__record_result__('test20035', 'FAILING', result)

# Test 19924
# --- translated method: test19924 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 43, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate("`^%HlE[", 2, 43, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "`^%HlE[", 1195, 55, "`^%HlE[")
__record_result__('test19924', 'FAILING', result)

# Test 19824
# --- translated method: test19824 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ")
string2 = WordUtils.swapCase("")
string3 = WordUtils.uncapitalize("")
string4 = WordUtils.initials("", JObject(None, JArray(JChar)))
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.capitalize("", JObject(None, JArray(JChar)))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "jr", 4, 2, "")
__record_result__('test19824', 'FAILING', result)

# Test 19826
# --- translated method: test19826 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate("`^%HlE[", 2, 1245, "`^%HlE[")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "`^%HlE[", 1195, 55, "`^%HlE[")
__record_result__('test19826', 'FAILING', result)

# Test 3056
# --- translated method: test3056 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate("`^%HlE[", 2, 1245, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "`^%HlE[", 1195, 55, "`^%HlE[")
__record_result__('test3056', 'FAILING', result)

# Test 3886
# --- translated method: test3886 ---
int0 = (-343)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -343
result = oracle_abbreviate(WordUtils, "?(:IyT3 lCc#,]", (-343), (-343), "?(:IyT3 lCc#,]")
__record_result__('test3886', 'FAILING', result)

# Test 104
# --- translated method: test104 ---
string0 = WordUtils.swapCase("}%uJ&I{+3k%t")
string1 = WordUtils.wrap("user.name", 2, "}%uJ&I{+3k%t", True)
string2 = WordUtils.capitalize("!!dGEnX1X7")
charArray0 = JArray(JChar)(4)
char0 = '+'
charArray0[0] = JChar('+')
char1 = '\\'
charArray0[1] = JChar('\\')
charArray0[2] = JChar('+')
char2 = '0'
charArray0[3] = JChar('0')
string3 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0)
string4 = WordUtils.capitalize("")
wordUtils0 = WordUtils()
string5 = WordUtils.capitalizeFully("@qv'n*nLL")
string6 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0)
string7 = WordUtils.capitalizeFully("", charArray0)
string8 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-2217), 2, "user.name")
string9 = WordUtils.uncapitalize("GN/+;")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2217
result = oracle_abbreviate(WordUtils, "GN/+;", (-2217), (-2217), "AIX")
__record_result__('test104', 'FAILING', result)

# Test 24
# --- translated method: test24_dup2 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup2 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 27162
# --- translated method: test27162 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate("woT=/I", (-1), (-1), "")
charArray0 = JArray(JChar)(0)
string3 = WordUtils.initials("woT=/I", charArray0)
string4 = WordUtils.abbreviate("", 598, (-1), JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "@T$B|f5", 598, (-1), "")
__record_result__('test27162', 'FAILING', result)

# Test 24253
# --- translated method: test24253 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), 53, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 53, 5, "woT=/9I")
charArray0 = JArray(JChar)(9)
charArray0[0] = JChar('l')
charArray0[1] = JChar('r')
string4 = WordUtils.capitalize("#(i6", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "woT=/9I", 53, (-251), "defects4j.instrumentation.enabled")
__record_result__('test24253', 'FAILING', result)

# Test 23192
# --- translated method: test23192 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate("", (-1), (-312), "")
charArray0 = JArray(JChar)(0)
string3 = WordUtils.initials("", charArray0)
string4 = WordUtils.abbreviate("", (-1), (-312), "")
string5 = WordUtils.uncapitalize("l30?sFn)\"G/40v/3j")
string6 = WordUtils.swapCase("Hg-36BXl")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "!CW", 983, 4, "<?Nc")
__record_result__('test23192', 'FAILING', result)

# Test 19345
# --- translated method: test19345 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.initials("woT=/9I")
string4 = WordUtils.abbreviate("", 21, (-1), "l30?sFn)\"G/40v/3j")
string5 = WordUtils.capitalize("woT=/9I")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "9c@)", 2776, (-1), "w")
__record_result__('test19345', 'FAILING', result)

# Test 19157
# --- translated method: test19157 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
charArray0 = JArray(JChar)(3)
charArray0[0] = JChar('j')
charArray0[1] = JChar('r')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "4.9", 21, 2, "9c@)")
__record_result__('test19157', 'FAILING', result)

# Test 18998
# --- translated method: test18998 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2, (-1), "")
string6 = WordUtils.capitalize("")
string7 = WordUtils.abbreviate("woT=/9I", 5, 1953, JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 1953, 25, "java.specification.name")
__record_result__('test18998', 'FAILING', result)

# Test 18964
# --- translated method: test18964 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate("", (-1), (-1090), "woT=/I")
string3 = WordUtils.wrap("", 1)
string4 = WordUtils.abbreviate("woT=/I", 1, 1, "")
string5 = WordUtils.uncapitalize("")
string6 = WordUtils.swapCase("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "<?Nc", 983, 983, "")
__record_result__('test18964', 'FAILING', result)

# Test 18867
# --- translated method: test18867 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "woT=/9I", 99, (-1), "*e7?xJ1;_{U1+bDh")
__record_result__('test18867', 'FAILING', result)

# Test 27073
# --- translated method: test27073 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test27073', 'FAILING', result)

# Test 27073
# --- translated method: test27073 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test27073', 'FAILING', result)

# Test 712
# --- translated method: test712 ---
string0 = WordUtils.wrap("", 2455)
string1 = WordUtils.uncapitalize("AP$^>F24'")
string2 = WordUtils.abbreviate("aP$^>F24'", 0, 0, "AP$^>F24'")
string3 = WordUtils.abbreviate("aP$^>F24'", 2, (-1), "WiwSV>)(\u0007:i@5xrt")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "AP$^>F24'", 110, 1072, JObject(None, JClass("java.lang.String")))
__record_result__('test712', 'FAILING', result)

# Test 32
# --- translated method: test32_dup1 ---
string0 = WordUtils.initials("")
charArray0 = JArray(JChar)(1)
charArray0[0] = JChar('4')
string1 = WordUtils.capitalizeFully("", charArray0)
string2 = WordUtils.capitalize("Tkw!C", charArray0)
string3 = WordUtils.initials("Tkw!C")
string4 = WordUtils.wrap("", 0)
string5 = WordUtils.wrap("", 1902, "", True)
string6 = WordUtils.abbreviate("h+jDs 2woT+9g|'rkk{", 0, 0, "Tkw!C")
string7 = WordUtils.capitalize("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "vPN>GZ5PHvL0", 1902, 0, "h+jDs 2woT+9g|'rkk{")
__record_result__('test32', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 24
# --- translated method: test24_dup3 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup3 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 743
# --- translated method: test743 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test743', 'FAILING', result)

# Test 2829
# --- translated method: test2829 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = "}k./N4>)At^CL\\2WR"
wordUtils0 = WordUtils()
int0 = (-258)
string2 = "`,"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -258
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40v/3j", (-258), (-258), "`,")
__record_result__('test2829', 'FAILING', result)

# Test 2331
# --- translated method: test2331 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
int0 = (-399)
string1 = WordUtils.initials("l30?sFn)\"G/40v/3j", charArray0)
string2 = WordUtils.initials("l30?sFn)\"G/40v/3j")
int1 = (-2438)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -399
result = oracle_abbreviate(WordUtils, "l", (-399), (-2438), "Windows")
__record_result__('test2331', 'FAILING', result)

# Test 4585
# --- translated method: test4585 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test4585', 'FAILING', result)

# Test 5684
# --- translated method: test5684 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40v/3j")
__record_result__('test5684', 'FAILING', result)

# Test 794
# --- translated method: test794 ---
charArray0 = JArray(JChar)(7)
charArray0[0] = JChar('t')
charArray0[1] = JChar('k')
charArray0[2] = JChar('K')
charArray0[3] = JChar(';')
int0 = 13
string0 = "ZFGQZeWKcq"
string1 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq")
int1 = (-1151)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
result = oracle_abbreviate(WordUtils, " is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!")
__record_result__('test794', 'FAILING', result)

# Test 568
# --- translated method: test568 ---
charArray0 = JArray(JChar)(7)
charArray0[0] = JChar('t')
charArray0[1] = JChar('k')
charArray0[2] = JChar('K')
charArray0[3] = JChar(';')
string0 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
result = oracle_abbreviate(WordUtils, " is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!")
__record_result__('test568', 'FAILING', result)

# Test 24
# --- translated method: test24_dup4 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup4 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 23360
# --- translated method: test23360 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('\u0000')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-5), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-5), 575, "")
string5 = WordUtils.abbreviate("", 2039, 2039, "")
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string7 = WordUtils.initials("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "@mDc)", 575, 178, "org.apache.commons.lang.WordUtils")
__record_result__('test23360', 'FAILING', result)

# Test 20115
# --- translated method: test20115 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "hmMaY=sc:iL!R", 22, 575, "")
__record_result__('test20115', 'FAILING', result)

# Test 6964
# --- translated method: test6964 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "Java.vendor", 2039, (-1), "|% tw<|&768))JFloat(5)\"")
__record_result__('test6964', 'FAILING', result)

# Test 6910
# --- translated method: test6910 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.abbreviate("", (-351), (-1), "")
string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "hmMaY=sc:iL!R", 22, 575, "")
__record_result__('test6910', 'FAILING', result)

# Test 6730
# --- translated method: test6730 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('\u0000')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.abbreviate("", (-351), (-1), "")
string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string4 = WordUtils.abbreviate("", 2039, 2039, "")
string5 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string6 = WordUtils.capitalizeFully("_-x")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 575, 575, "&O")
__record_result__('test6730', 'FAILING', result)

# Test 6135
# --- translated method: test6135 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('\u0000')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string7 = WordUtils.capitalizeFully("_-x")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 575, 575, "&O")
__record_result__('test6135', 'FAILING', result)

# Test 5869
# --- translated method: test5869 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate("", 4, 575, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "_-x o>!sH/IJr)", 2039, 4, ") ^L~[>\u0007Qy>")
__record_result__('test5869', 'FAILING', result)

# Test 5220
# --- translated method: test5220 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "nvI(o%a?q)", 248, 17, "nvI(o%a?q)")
__record_result__('test5220', 'FAILING', result)

# Test 23511
# --- translated method: test23511 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 4230, (-468), "v/3j")
__record_result__('test23511', 'FAILING', result)

# Test 12740
# --- translated method: test12740 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('\u0000')
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate("", (-351), (-1), "")
int0 = 575
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
result = oracle_abbreviate(WordUtils, "_-x o>!sH/IJr)", (-1), (-351), "")
__record_result__('test12740', 'FAILING', result)

# Test 11754
# --- translated method: test11754 ---
#string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
string1 = WordUtils.abbreviate(" ", 1, 743, "")
string2 = WordUtils.abbreviate("", 1765, 1765, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, ";_b", 30, 1, " ")
__record_result__('test11754', 'FAILING', result)

# Test 24
# --- translated method: test24_dup5 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup5 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 22128
# --- translated method: test22128 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", (-1068), 10, "!3)iu$.5y_ybs;")
charArray0 = JArray(JChar)(2)
charArray0[1] = JChar('\u0000')
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
__record_result__('test22128', 'FAILING', result)

# Test 22086
# --- translated method: test22086 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C")
charArray0 = JArray(JChar)(2)
charArray0[0] = JChar('\\')
charArray0[1] = JChar(',')
string3 = WordUtils.uncapitalize("", charArray0)
string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 10, 1326, "")
__record_result__('test22086', 'FAILING', result)

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = JArray(JChar)(2)
charArray0[1] = JChar('\u0000')
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
__record_result__('test20726', 'FAILING', result)

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test22170', 'FAILING', result)

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test21401', 'FAILING', result)

# Test 17522
# --- translated method: test17522 ---
#string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")
__record_result__('test17522', 'FAILING', result)

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "HN", 32, 1326, "&")
__record_result__('test18561', 'FAILING', result)


# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 18
# --- translated method: test18 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('')
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils")
string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0)
string3 = WordUtils.swapCase(JObject(None, JClass("java.lang.String")))
string4 = WordUtils.abbreviate("java.endorsed.dirs", 4, 4, "java.endorsed.dirs")
string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0)
string6 = WordUtils.initials("EptD4#0}1&7Dv/3j")
string7 = WordUtils.abbreviate("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs")
string8 = WordUtils.capitalize(" ", charArray0)
string9 = WordUtils.capitalize("javajava.endorsed.dirs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 64, (-2943), "javajava.endorsed.dirs")
__record_result__('test18', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 304
# --- translated method: test304 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test304', 'FAILING', result)

# Test 22086
# --- translated method: test22086 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C")
charArray0 = JArray(JChar)(2)
charArray0[0] = JChar('\\')
charArray0[1] = JChar(',')
string3 = WordUtils.uncapitalize("", charArray0)
string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, " ", 10, 1326, "")
__record_result__('test22086', 'FAILING', result)

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = JArray(JChar)(2)
charArray0[1] = JChar('\u0000')
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
__record_result__('test20726', 'FAILING', result)

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test22170', 'FAILING', result)

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test21401', 'FAILING', result)

# Test 17522
# --- translated method: test17522 ---
#string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")
__record_result__('test17522', 'FAILING', result)

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "HN", 32, 1326, "&")
__record_result__('test18561', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = JArray(JChar)(2)
charArray0[1] = JChar('\u0000')
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
__record_result__('test20726', 'FAILING', result)

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test22170', 'FAILING', result)

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test21401', 'FAILING', result)

# Test 17522
# --- translated method: test17522 ---
#string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")
__record_result__('test17522', 'FAILING', result)

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test22170', 'FAILING', result)

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")
__record_result__('test21401', 'FAILING', result)

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "HN", 32, 1326, "&")
__record_result__('test18561', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 24
# --- translated method: test24_dup6 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('n')
charArray0[1] = JChar('a')
charArray0[2] = JChar(']')
charArray0[3] = JChar('J')
charArray0[4] = JChar('(')
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "'Mh{Dq.=6:", 697, 0, "4.1")
__record_result__('test24', 'FAILING', result)

# Test 3
# --- translated method: test3_dup6 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
charArray0[1] = JChar('+')
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test3', 'FAILING', result)

# Test 304
# --- translated method: test304 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")
__record_result__('test304', 'FAILING', result)

# Test 23548
# --- translated method: test23548 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.initials("")
string2 = WordUtils.abbreviate("", 52, 52, "")
string3 = WordUtils.initials("")
string4 = WordUtils.abbreviate("PX7lIG C25a\"", (-3834), 32, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_abbreviate(WordUtils, "d$z^]Oa:i>&Z]-aO", 2221, 32, JObject(None, JClass("java.lang.String")))
__record_result__('test23548', 'FAILING', result)
