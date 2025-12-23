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
from jpype import JClass, JObject, JArray, JChar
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

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 15173
# --- translated method: test15173 ---
charArray0 = JArray(JChar)(4)
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test15173', 'PASSING', result)

# Test 10610
# --- translated method: test10610 ---
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('h')
int0 = 0
string0 = WordUtils.capitalizeFully("Hal!YXDE")
result = oracle_abbreviate(WordUtils, "", 2883, 4405, JObject(None, JClass("java.lang.String")))
__record_result__('test10610', 'PASSING', result)

# Test 20088
# --- translated method: test20088 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test20088', 'PASSING', result)

# Test 3577
# --- translated method: test3577 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test3577', 'PASSING', result)

# # Test 32
# # --- translated method: test32 ---
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), 0, 0, JObject(None, JClass("java.lang.String")))
__record_result__('test32', 'PASSING', result)

# Test 1346
# --- translated method: test1346 ---
int0 = 0
result = oracle_abbreviate(WordUtils, " ", (-240), 0, " ")
__record_result__('test1346', 'PASSING', result)

# Test 259
# --- translated method: test259 ---
charArray0 = JArray(JChar)(4)
string0 = WordUtils.initials("org.aache.commons.lang.WrdUtils", charArray0)
string1 = WordUtils.capitalizeFully("org.aache.commons.lang.WrdUtils")
string2 = WordUtils.swapCase("os.version")
charArray1 = JArray(JChar)(5)
charArray1[0] = JChar('S')
charArray1[1] = JChar('S')
charArray1[2] = JChar('S')
charArray1[3] = JChar('S')
charArray1[4] = JChar('D')
string3 = WordUtils.uncapitalize("o", charArray1)
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), 2, 95, "org.aache.commons.lang.WrdUtils")
__record_result__('test259', 'PASSING', result)

# Test 20626
# --- translated method: test20626 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test20626', 'PASSING', result)
result = oracle_abbreviate(WordUtils, "", 1245, 64, "l30?sFn)\"G/40v/3j")
__record_result__('test20626', 'PASSING', result)

# Test 16192
# --- translated method: test16192 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test16192', 'PASSING', result)

# Test 2915
# --- translated method: test2915 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test2915', 'PASSING', result)
charArray0 = None
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), (-1137), (-393), JObject(None, JClass("java.lang.String")))
__record_result__('test2915', 'PASSING', result)

# Test 2548
# --- translated method: test2548 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('')
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test2548', 'PASSING', result)

# Test 23627
# --- translated method: test23627 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test23627', 'PASSING', result)

# Test 6746
# --- translated method: test6746 ---
charArray0 = JArray(JChar)(4)
charArray0[1] = JChar('\u0000')
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test6746', 'PASSING', result)

# Test 1178
# --- translated method: test1178 ---
wordUtils0 = WordUtils()
string0 = WordUtils.swapCase("WDz%n$P")
string1 = WordUtils.wrap(" ", 679, JObject(None, JClass("java.lang.String")), True)
string2 = "defects4j.instrumentation.enabled"
string3 = WordUtils.capitalize("defects4j.instrumentation.enabled")
string4 = ";>uugCwKvh52Pi;h#n"
charArray0 = JArray(JChar)(9)
charArray0[0] = JChar('u')
charArray0[1] = JChar('L')
charArray0[2] = JChar(']')
charArray0[3] = JChar('R')
charArray0[4] = JChar(',')
charArray0[5] = JChar('S')
charArray0[6] = JChar('8')
charArray0[7] = JChar('b')
charArray0[8] = JChar('L')
string5 = WordUtils.initials(";>uugCwKvh52Pi;h#n", charArray0)
int0 = 0
result = oracle_abbreviate(WordUtils, " <", 0, 0, " <")
__record_result__('test1178', 'PASSING', result)

# Test 58
# --- translated method: test58 ---
result = oracle_abbreviate(WordUtils, "", 464, 464, "q'xf-u>[")
__record_result__('test58', 'PASSING', result)

# Test 12316
# --- translated method: test12316 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
result = oracle_abbreviate(WordUtils,"l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test12316', 'PASSING', result)
result = oracle_abbreviate(WordUtils,"l30?sFn)\"G/40v/3j", 3, 3, "l30?sFn)\"G/40v/3j")
__record_result__('test12316', 'PASSING', result)
string2 = ""
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40v/3j", 3, (-468), "l30l30?sFn)\"G/40v/3j")
__record_result__('test12316', 'PASSING', result)

# Test 38
# --- translated method: test38_dup1 ---
result = oracle_abbreviate(WordUtils, "", 1028, 1028, "")
__record_result__('test38', 'PASSING', result)

# Test 84
# --- translated method: test84 ---
result = oracle_abbreviate(WordUtils, "!}-2$Z_^]!", 0, 0, JObject(None, JClass("java.lang.String")))
__record_result__('test84', 'PASSING', result)
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), 0, 0, "[Defects4J_BugReport_Violation]")
__record_result__('test84', 'PASSING', result)
string2 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")), JObject(None, JArray(JChar)))
string3 = WordUtils.initials("java.vm.specification.name", JObject(None, JArray(JChar)))
string4 = WordUtils.wrap("9rqhb%[crollF/1@", 0)
string5 = WordUtils.swapCase("=Veb!|I^Hydzr")
string6 = WordUtils.initials("mES)K~>U&f>*Mn")
result = oracle_abbreviate(WordUtils, "9rqhb%[crollF/1@", 0, 1779, "=vEB!|i^hYDZR")
__record_result__('test84', 'PASSING', result)

# Test 36898
# --- translated method: test36898 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test36898', 'PASSING', result)

# Test 2222
# --- translated method: test2222 ---
charArray0 = JArray(JChar)(6)
charArray0[0] = JChar('m')
charArray0[2] = JChar('g')
charArray0[3] = JChar('p')
charArray0[4] = JChar('~')
charArray0[5] = JChar('8')
string0 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
string1 = WordUtils.wrap(JObject(None, JClass("java.lang.String")), (-1))
string2 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
string3 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
int0 = 2565
result = oracle_abbreviate(WordUtils, "", 2565, 4, "")
__record_result__('test2222', 'PASSING', result)

# Test 1638
# --- translated method: test1638 ---
string0 = WordUtils.wrap(" )", 0)
string1 = WordUtils.uncapitalize("", JObject(None, JArray(JChar)))
wordUtils0 = WordUtils()
string2 = WordUtils.capitalize("java.runtime.name", JObject(None, JArray(JChar)))
result = oracle_abbreviate(WordUtils, "", 0, 0, "java.runtime.version")
__record_result__('test1638', 'PASSING', result)

# Test 3272
# --- translated method: test3272 ---
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('+')
string0 = "2xj J*#i!.+%dN0=a>"
result = oracle_abbreviate(WordUtils,"", 0, 0, "2xj J*#i!.+%dN0=a>")
__record_result__('test3272', 'PASSING', result)
string2 = WordUtils.initials("< b[$J:^l:WD/MnN", charArray0)
result = oracle_abbreviate(WordUtils, "", 4456, 4456, "")
__record_result__('test3272', 'PASSING', result)

# Test 311
# --- translated method: test311_dup1 ---
int0 = 0
string0 = WordUtils.wrap("", 0)
result = oracle_abbreviate(WordUtils,"", 0, 0, "")
__record_result__('test311', 'PASSING', result)
wordUtils0 = WordUtils()
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('%')
charArray0[1] = JChar('W')
charArray0[2] = JChar('I')
charArray0[3] = JChar('I')
string2 = WordUtils.initials("gIjpXbr8", charArray0)
result = oracle_abbreviate(WordUtils, "", (-1), 0, "")
__record_result__('test311', 'PASSING', result)

# Test 16896
# --- translated method: test16896 ---
wordUtils0 = WordUtils()
string1 = WordUtils.swapCase(" ")
charArray0 = JArray(JChar)(3)
charArray0[0] = JChar('o')
string2 = WordUtils.uncapitalize("")
string3 = WordUtils.capitalize("", charArray0)
result = oracle_abbreviate(WordUtils, " ", (-1), (-1), ".&lE")
__record_result__('test16896', 'PASSING', result)

# Test 2115
# --- translated method: test2115 ---
result = oracle_abbreviate(WordUtils,"", (-1561), (-1561), "")
__record_result__('test2115', 'PASSING', result)
result = oracle_abbreviate(WordUtils, "", 573, (-1561), "")
__record_result__('test2115', 'PASSING', result)

# Test 20456
# --- translated method: test20456 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test20456', 'PASSING', result)

# Test 370
# --- translated method: test370 ---
string0 = WordUtils.uncapitalize("")
charArray0 = JArray(JChar)(5)
charArray0[0] = JChar('g')
charArray0[1] = JChar('j')
int0 = 64
result = oracle_abbreviate(WordUtils, "", 64, 64, "Qrx!l<GS_2z,>3'oM")
__record_result__('test370', 'PASSING', result)

# Test 88
# --- translated method: test88 ---
string0 = "9$k\\ 6`@N)|G<L.23"
string1 = WordUtils.uncapitalize("9$k 6`@N)|G<L.23")
result = oracle_abbreviate(WordUtils, "9$k 6`@N)|G<L.23", 4, 2260, "defects4j.instrumentation.enabled")
__record_result__('test88', 'PASSING', result)

# Test 86
# --- translated method: test86 ---
string0 = "@6"
string1 = WordUtils.uncapitalize("@6")
string2 = WordUtils.initials("@6")
string3 = "u:rc8'I7"
charArray0 = JArray(JChar)(0)
string4 = WordUtils.uncapitalize("u:rc8'I7", charArray0)
string5 = WordUtils.swapCase("u:rc8'I7")
string6 = WordUtils.capitalize("")
result = oracle_abbreviate(WordUtils, "", 4020, (-3093), "")
__record_result__('test86', 'PASSING', result)

# Test 24348
# --- translated method: test24348 ---
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test24348', 'PASSING', result)

# Test 11117
# --- translated method: test11117 ---
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test11117', 'PASSING', result)

# Test 9318
# --- translated method: test9318 ---
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test9318', 'PASSING', result)

# Test 2213
# --- translated method: test2213 ---
result = oracle_abbreviate(WordUtils, "l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test2213', 'PASSING', result)

# Test 1545
# --- translated method: test1545 ---
charArray0 = JArray(JChar)(4)
result = oracle_abbreviate(WordUtils,"Windows NT", (-233), 2, "Windows NT")
__record_result__('test1545', 'PASSING', result)
string1 = WordUtils.swapCase(" ")
string2 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
string3 = WordUtils.initials("7m=b", charArray0)
string4 = WordUtils.capitalizeFully("1cFyhJ", charArray0)
string5 = WordUtils.wrap("Minimum abbreviation width is 4", 608)
string6 = WordUtils.capitalizeFully("[Defects4J_BugReport_Violation]")
result = oracle_abbreviate(WordUtils, "#K_@^ KKp#`26hA(Dvx", (-490), 729, " ")
__record_result__('test1545', 'PASSING', result)

# Test 254
# --- translated method: test254 ---
charArray0 = JArray(JChar)(8)
int0 = 39
string0 = WordUtils.wrap("java.awt.headless", 39, "Windows 9", True)
int1 = 1203
int2 = 145
result = oracle_abbreviate(WordUtils, "", 1203, 145, JObject(None, JClass("java.lang.String")))
__record_result__('test254', 'PASSING', result)

# Test 30724
# --- translated method: test30724 ---
charArray0 = JArray(JChar)(5)
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test30724', 'PASSING', result)

# Test 9224
# --- translated method: test9224 ---
result = oracle_abbreviate(WordUtils,"l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test9224', 'PASSING', result)
result = oracle_abbreviate(WordUtils, "", 4, 4, "")
__record_result__('test9224', 'PASSING', result)

# Test 8397
# --- translated method: test8397 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test8397', 'PASSING', result)

# Test 2153
# --- translated method: test2153 ---
result = oracle_abbreviate(WordUtils, "l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
__record_result__('test2153', 'PASSING', result)

# Test 795
# --- translated method: test795 ---
string0 = WordUtils.wrap("->#-", (-2378), " ", False)
string1 = WordUtils.wrap("->#-", (-2378))
string2 = WordUtils.capitalize(" ")
result = oracle_abbreviate(WordUtils," ", (-2378), 2, "")
__record_result__('test795', 'PASSING', result)
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), 1960, (-2378), "->#-")
__record_result__('test795', 'PASSING', result)

# Test 2376
# --- translated method: test2376 ---
string0 = WordUtils.swapCase("defects4j.instrumentation.enabled")
string1 = WordUtils.uncapitalize("DEFECTS4J.INSTRUMENTATION.ENABLED")
result = oracle_abbreviate(WordUtils, "v1i~64+wwo~X4", 13, 351, "defects4j.instrumentation.enabled")
__record_result__('test2376', 'PASSING', result)

# Test 1432
# --- translated method: test1432 ---
result = oracle_abbreviate(WordUtils,JObject(None, JClass("java.lang.String")), 0, 0, JObject(None, JClass("java.lang.String")))
__record_result__('test1432', 'PASSING', result)
string1 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
result = oracle_abbreviate(WordUtils,JObject(None, JClass("java.lang.String")), 0, 0, "java.vendor.url")
__record_result__('test1432', 'PASSING', result)
string3 = WordUtils.swapCase("[")
string4 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")))
charArray0 = JArray(JChar)(5)
string5 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
string6 = WordUtils.capitalizeFully("", charArray0)
string7 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
string8 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), 5, 0, JObject(None, JClass("java.lang.String")))
__record_result__('test1432', 'PASSING', result)

# Test 4931
# --- translated method: test4931 ---
string0 = WordUtils.swapCase("")
string1 = "5.0"
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), (-1), (-2168), "5.0")
__record_result__('test4931', 'PASSING', result)

# Test 3167
# --- translated method: test3167 ---
string0 = WordUtils.initials("1TJ-CBV;K")
charArray0 = JArray(JChar)(4)
charArray0[0] = JChar('J')
charArray0[1] = JChar('p')
charArray0[2] = JChar('q')
result = oracle_abbreviate(WordUtils, "Cannot pad a negative amount: ", 7, 7, "R;;-q2c/vJlkW")
__record_result__('test3167', 'PASSING', result)

# Test 80
# --- translated method: test80 ---
string0 = WordUtils.initials("gL.98xG+`SsRp;FT", JObject(None, JArray(JChar)))
result = oracle_abbreviate(WordUtils," ", (-1), (-1), "")
__record_result__('test80', 'PASSING', result)
string2 = WordUtils.wrap("[Defects4J_BugReport_Violation]", 0, "vL3|", False)
result = oracle_abbreviate(WordUtils, "", 0, 531, "")
__record_result__('test80', 'PASSING', result)

# Test 28
# --- translated method: test28 ---
result = oracle_abbreviate(WordUtils, "Gz1T)", 0, (-898), "")
__record_result__('test28', 'PASSING', result)

# Test 1950
# --- translated method: test1950 ---
string0 = WordUtils.initials(" ")
string1 = WordUtils.capitalizeFully("")
int0 = (-1003)
string2 = WordUtils.wrap("java.runtime.name", (-1003))
charArray0 = JArray(JChar)(9)
charArray0[0] = JChar('x')
charArray0[1] = JChar('(')
charArray0[2] = JChar('r')
charArray0[3] = JChar('B')
charArray0[4] = JChar('C')
charArray0[5] = JChar('E')
charArray0[6] = JChar('F')
charArray0[7] = JChar('F')
charArray0[8] = JChar('j')
string3 = WordUtils.capitalizeFully("java.runtime.name", charArray0)
string4 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")))
result = oracle_abbreviate(WordUtils,"1.1", (-1003), 21, "#9y|Ix6]%`gRV^")
__record_result__('test1950', 'PASSING', result)
result = oracle_abbreviate(WordUtils, JObject(None, JClass("java.lang.String")), (-4789), (-1870), "java.runtime.name")
__record_result__('test1950', 'PASSING', result)

# Test 3583
# --- translated method: test3583 ---
result = oracle_abbreviate(WordUtils,"", 1992, 1992, "org.apache.commons.lang.WordUtils")
string1 = WordUtils.initials("")
string2 = WordUtils.initials("")
boolean0 = False
string3 = WordUtils.wrap("", 1992, "", False)
charArray0 = JArray(JChar)(0)
string4 = WordUtils.capitalizeFully("", charArray0)
string5 = WordUtils.initials("", charArray0)
string6 = "SunOS"
string7 = WordUtils.capitalizeFully("SunOS", JObject(None, JArray(JChar)))
string8 = ")A"
string9 = WordUtils.capitalize(")A")
int0 = 12
string10 = WordUtils.abbreviate("", 21, 12, "")
result = oracle_abbreviate(WordUtils, ")A", 2, (-2967), "")
__record_result__('test3583', 'PASSING', result)

# Test 3286
# --- translated method: test3286 ---
string0 = WordUtils.wrap("Linux", 0, "", False)
result = oracle_abbreviate(WordUtils, "", 5, 0, "Linux")
__record_result__('test3286', 'PASSING', result)
