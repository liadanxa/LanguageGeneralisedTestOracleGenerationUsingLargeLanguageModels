import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-55b-bundle"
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
from org.apache.commons.lang.time import StopWatch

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
# Test 5813
# --- translated method: test5813 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test5813', 'FAILING', result)

# Test 2343
# --- translated method: test2343 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test2343', 'FAILING', result)

# Test 57576
# --- translated method: test57576 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test57576', 'FAILING', result)

# Test 56714
# --- translated method: test56714 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test56714', 'FAILING', result)

# Test 56028
# --- translated method: test56028 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test56028', 'FAILING', result)

# Test 55158
# --- translated method: test55158 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test55158', 'FAILING', result)

# Test 48778
# --- translated method: test48778 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
stopWatch2.start()
stopWatch2.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test48778', 'FAILING', result)

# Test 59452
# --- translated method: test59452 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
string1 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test59452', 'FAILING', result)

# Test 58955
# --- translated method: test58955 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.reset()
stopWatch2 = StopWatch()
stopWatch2.reset()
stopWatch2.start()
stopWatch2.stop()
stopWatch3 = StopWatch()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch3, )
__record_result__('test58955', 'FAILING', result)

# Test 58657
# --- translated method: test58657 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch0.toString()
long0 = stopWatch0.getTime()
stopWatch1.reset()
stopWatch1.start()
stopWatch0.stop()
stopWatch2 = StopWatch()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test58657', 'FAILING', result)

# Test 49779
# --- translated method: test49779 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.reset()
stopWatch1.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test49779', 'FAILING', result)

# Test 6
# --- translated method: test6 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test6', 'FAILING', result)

# Test 34607
# --- translated method: test34607 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_stop(stopWatch0, )
__record_result__('test34607', 'FAILING', result)

# Test 35466
# --- translated method: test35466 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test35466', 'FAILING', result)

# Test 32671
# --- translated method: test32671 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test32671', 'FAILING', result)

# Test 27567
# --- translated method: test27567 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch0.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test27567', 'FAILING', result)

# Test 31583
# --- translated method: test31583 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
long0 = stopWatch1.getTime()
stopWatch1.start()
stopWatch1.split()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test31583', 'FAILING', result)

# Test 35371
# --- translated method: test35371 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test35371', 'FAILING', result)

# Test 8498
# --- translated method: test8498 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
string0 = stopWatch0.toSplitString()
stopWatch0.suspend()
stopWatch0.unsplit()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_stop(stopWatch0, )
__record_result__('test8498', 'FAILING', result)

# Test 6749
# --- translated method: test6749 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
string0 = stopWatch0.toString()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test6749', 'FAILING', result)

# Test 22
# --- translated method: test22 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test22', 'FAILING', result)

# Test 32784
# --- translated method: test32784 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32784', 'FAILING', result)

# Test 31579
# --- translated method: test31579 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.stop()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31579', 'FAILING', result)

# Test 28519
# --- translated method: test28519 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test28519', 'FAILING', result)

# Test 1580
# --- translated method: test1580 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test1580', 'FAILING', result)

# Test 4
# --- translated method: test4 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test4', 'FAILING', result)

# Test 36702
# --- translated method: test36702 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
long0 = stopWatch2.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test36702', 'FAILING', result)

# Test 33027
# --- translated method: test33027 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test33027', 'FAILING', result)

# Test 34498
# --- translated method: test34498 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test34498', 'FAILING', result)

# Test 34815
# --- translated method: test34815 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test34815', 'FAILING', result)

# Test 4459
# --- translated method: test4459 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test4459', 'FAILING', result)

# Test 20
# --- translated method: test20 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test20', 'FAILING', result)

# Test 24998
# --- translated method: test24998 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.stop()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test24998', 'FAILING', result)

# Test 32522
# --- translated method: test32522 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test32522', 'FAILING', result)

# Test 26529
# --- translated method: test26529 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test26529', 'FAILING', result)

# Test 31846
# --- translated method: test31846 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31846', 'FAILING', result)

# Test 31540
# --- translated method: test31540 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31540', 'FAILING', result)

# Test 32581
# --- translated method: test32581 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_stop(stopWatch0, )
__record_result__('test32581', 'FAILING', result)

# Test 4416
# --- translated method: test4416 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
stopWatch0.unsplit()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_stop(stopWatch0, )
__record_result__('test4416', 'FAILING', result)

# Test 35159
# --- translated method: test35159 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch0.suspend()
string1 = stopWatch0.toString()
stopWatch1.stop()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test35159', 'FAILING', result)

# Test 24910
# --- translated method: test24910 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test24910', 'FAILING', result)

# Test 32967
# --- translated method: test32967 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32967', 'FAILING', result)

# Test 35228
# --- translated method: test35228 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test35228', 'FAILING', result)

# Test 35107
# --- translated method: test35107 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test35107', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test12', 'FAILING', result)

# Test 35685
# --- translated method: test35685 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
long0 = stopWatch1.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test35685', 'FAILING', result)

# Test 34974
# --- translated method: test34974 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test34974', 'FAILING', result)

# Test 31962
# --- translated method: test31962 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31962', 'FAILING', result)

# Test 35426
# --- translated method: test35426 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
long0 = stopWatch1.getTime()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test35426', 'FAILING', result)

# Test 35380
# --- translated method: test35380 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test35380', 'FAILING', result)

# Test 8
# --- translated method: test8 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test8', 'FAILING', result)

# Test 17885
# --- translated method: test17885 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch0.stop()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test17885', 'FAILING', result)

# Test 25042
# --- translated method: test25042 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test25042', 'FAILING', result)

# Test 29697
# --- translated method: test29697 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
stopWatch1.stop()
stopWatch0.suspend()
stopWatch2 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test29697', 'FAILING', result)

# Test 58
# --- translated method: test58 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test58', 'FAILING', result)

# Test 33846
# --- translated method: test33846 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test33846', 'FAILING', result)

# Test 32054
# --- translated method: test32054 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
stopWatch0.stop()
long0 = stopWatch0.getTime()
stopWatch2 = StopWatch()
stopWatch2.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test32054', 'FAILING', result)

# Test 22951
# --- translated method: test22951 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test22951', 'FAILING', result)

# Test 32824
# --- translated method: test32824 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test32824', 'FAILING', result)

# Test 33643
# --- translated method: test33643 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch1.reset()
stopWatch1.start()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test33643', 'FAILING', result)

# Test 28739
# --- translated method: test28739 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test28739', 'FAILING', result)

# Test 33431
# --- translated method: test33431 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test33431', 'FAILING', result)

# Test 31400
# --- translated method: test31400 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31400', 'FAILING', result)

# Test 14
# --- translated method: test14 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test14', 'FAILING', result)

# Test 2419
# --- translated method: test2419 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test2419', 'FAILING', result)

# Test 31063
# --- translated method: test31063 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31063', 'FAILING', result)

# Test 30882
# --- translated method: test30882 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test30882', 'FAILING', result)

# Test 29649
# --- translated method: test29649 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test29649', 'FAILING', result)

# Test 29255
# --- translated method: test29255 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
stopWatch2.reset()
stopWatch1.start()
stopWatch3 = StopWatch()
long0 = stopWatch2.getTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch3, )
__record_result__('test29255', 'FAILING', result)

# Test 30059
# --- translated method: test30059 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test30059', 'FAILING', result)

# Test 31225
# --- translated method: test31225 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test31225', 'FAILING', result)

# Test 2279
# --- translated method: test2279 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test2279', 'FAILING', result)

# Test 54
# --- translated method: test54 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test54', 'FAILING', result)

# Test 22
# --- translated method: test22_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test22', 'FAILING', result)

# Test 12
# --- translated method: test12_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test12', 'FAILING', result)

# Test 7610
# --- translated method: test7610 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test7610', 'FAILING', result)

# Test 34763
# --- translated method: test34763 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test34763', 'FAILING', result)

# Test 33655
# --- translated method: test33655 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test33655', 'FAILING', result)

# Test 27855
# --- translated method: test27855 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test27855', 'FAILING', result)

# Test 32735
# --- translated method: test32735 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32735', 'FAILING', result)

# Test 34471
# --- translated method: test34471 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test34471', 'FAILING', result)

# Test 26
# --- translated method: test26 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
string0 = stopWatch0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test26', 'FAILING', result)

# Test 1198
# --- translated method: test1198 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test1198', 'FAILING', result)

# Test 34889
# --- translated method: test34889 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test34889', 'FAILING', result)

# Test 32019
# --- translated method: test32019 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32019', 'FAILING', result)

# Test 33577
# --- translated method: test33577 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch2 = StopWatch()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test33577', 'FAILING', result)

# Test 34265
# --- translated method: test34265 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test34265', 'FAILING', result)

# Test 5803
# --- translated method: test5803 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
long0 = stopWatch0.getTime()
stopWatch0.suspend()
stopWatch1 = StopWatch()
long1 = stopWatch0.getTime()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test5803', 'FAILING', result)

# Test 1415
# --- translated method: test1415 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
string0 = stopWatch0.toSplitString()
long0 = stopWatch0.getTime()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test1415', 'FAILING', result)

# Test 64
# --- translated method: test64 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test64', 'FAILING', result)

# Test 36785
# --- translated method: test36785 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch2 = StopWatch()
string0 = stopWatch2.toString()
stopWatch0.stop()
stopWatch1.reset()
stopWatch2.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test36785', 'FAILING', result)

# Test 36740
# --- translated method: test36740 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test36740', 'FAILING', result)

# Test 35426
# --- translated method: test35426_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test35426', 'FAILING', result)

# Test 33736
# --- translated method: test33736 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
stopWatch0.stop()
stopWatch1.suspend()
stopWatch2 = StopWatch()
stopWatch1.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch2, )
__record_result__('test33736', 'FAILING', result)

# Test 32844
# --- translated method: test32844 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch0.start()
stopWatch1.start()
stopWatch0.stop()
stopWatch1.suspend()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32844', 'FAILING', result)

# Test 36448
# --- translated method: test36448 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch0.stop()
stopWatch1.reset()
stopWatch1.reset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch1, )
__record_result__('test36448', 'FAILING', result)

# Test 32507
# --- translated method: test32507 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test32507', 'FAILING', result)

# Test 8
# --- translated method: test8_dup1 ---
stopWatch0 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test8', 'FAILING', result)

# Test 33481
# --- translated method: test33481 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
stopWatch1 = StopWatch()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test33481', 'FAILING', result)

# Test 33458
# --- translated method: test33458 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.stop()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# Stopwatch is not running.
result = oracle_stop(stopWatch0, )
__record_result__('test33458', 'FAILING', result)
