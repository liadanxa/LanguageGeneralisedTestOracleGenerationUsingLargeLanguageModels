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

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 2367
# --- translated method: test2367 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test2367', 'PASSING', result)

# Test 78
# --- translated method: test78 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test78', 'PASSING', result)

# Test 35161
# --- translated method: test35161 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35161', 'PASSING', result)

# Test 33630
# --- translated method: test33630 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch0, )
__record_result__('test33630', 'PASSING', result)

# Test 27406
# --- translated method: test27406 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test27406', 'PASSING', result)

# Test 35073
# --- translated method: test35073 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35073', 'PASSING', result)

# Test 2618
# --- translated method: test2618 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test2618', 'PASSING', result)

# Test 17961
# --- translated method: test17961 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test17961', 'PASSING', result)

# Test 18747
# --- translated method: test18747 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch1, )
__record_result__('test18747', 'PASSING', result)

# Test 27881
# --- translated method: test27881 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch0, )
__record_result__('test27881', 'PASSING', result)

# Test 30133
# --- translated method: test30133 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test30133', 'PASSING', result)

# Test 32290
# --- translated method: test32290 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test32290', 'PASSING', result)

# Test 643
# --- translated method: test643 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test643', 'PASSING', result)

# Test 36385
# --- translated method: test36385 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test36385', 'PASSING', result)

# Test 36197
# --- translated method: test36197 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch0, )
__record_result__('test36197', 'PASSING', result)

# Test 35708
# --- translated method: test35708 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35708', 'PASSING', result)

# Test 31921
# --- translated method: test31921 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test31921', 'PASSING', result)

# Test 32685
# --- translated method: test32685 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test32685', 'PASSING', result)

# Test 32633
# --- translated method: test32633 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test32633', 'PASSING', result)

# Test 26580
# --- translated method: test26580 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test26580', 'PASSING', result)

# Test 31969
# --- translated method: test31969 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test31969', 'PASSING', result)

# Test 25381
# --- translated method: test25381 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
stopWatch0.split()
stopWatch0.split()
result = oracle_stop(stopWatch0, )
__record_result__('test25381', 'PASSING', result)

# Test 469
# --- translated method: test469 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test469', 'PASSING', result)

# Test 34422
# --- translated method: test34422 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34422', 'PASSING', result)

# Test 29137
# --- translated method: test29137 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
string0 = stopWatch1.toString()
stopWatch1.start()
stopWatch0.suspend()
stopWatch1.stop()
result = oracle_stop(stopWatch0, )
__record_result__('test29137', 'PASSING', result)

# Test 30689
# --- translated method: test30689 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test30689', 'PASSING', result)

# Test 34865
# --- translated method: test34865 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34865', 'PASSING', result)

# Test 1402
# --- translated method: test1402 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test1402', 'PASSING', result)

# Test 1110
# --- translated method: test1110 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.split()
result = oracle_stop(stopWatch0, )
__record_result__('test1110', 'PASSING', result)

# Test 10
# --- translated method: test10 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.split()
result = oracle_stop(stopWatch0, )
__record_result__('test10', 'PASSING', result)

# Test 34810
# --- translated method: test34810 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34810', 'PASSING', result)

# Test 33797
# --- translated method: test33797 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test33797', 'PASSING', result)

# Test 34692
# --- translated method: test34692 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34692', 'PASSING', result)

# Test 34720
# --- translated method: test34720 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34720', 'PASSING', result)

# Test 4236
# --- translated method: test4236 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test4236', 'PASSING', result)

# Test 999
# --- translated method: test999 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test999', 'PASSING', result)

# Test 32513
# --- translated method: test32513 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
result = oracle_stop(stopWatch1, )
__record_result__('test32513', 'PASSING', result)

# Test 32582
# --- translated method: test32582 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
stopWatch0.suspend()
string0 = stopWatch1.toString()
string1 = stopWatch1.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test32582', 'PASSING', result)

# Test 29404
# --- translated method: test29404 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
stopWatch0.stop()
result = oracle_stop(stopWatch1, )
__record_result__('test29404', 'PASSING', result)

# Test 22481
# --- translated method: test22481 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
string0 = stopWatch1.toString()
result = oracle_stop(stopWatch1, )
__record_result__('test22481', 'PASSING', result)

# Test 31663
# --- translated method: test31663 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test31663', 'PASSING', result)

# Test 30356
# --- translated method: test30356 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test30356', 'PASSING', result)

# Test 3109
# --- translated method: test3109 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
string1 = stopWatch0.toString()
stopWatch0.start()
string2 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test3109', 'PASSING', result)

# Test 708
# --- translated method: test708 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test708', 'PASSING', result)

# Test 31888
# --- translated method: test31888 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test31888', 'PASSING', result)

# Test 32570
# --- translated method: test32570 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test32570', 'PASSING', result)

# Test 32354
# --- translated method: test32354 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test32354', 'PASSING', result)

# Test 29362
# --- translated method: test29362 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.reset()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test29362', 'PASSING', result)

# Test 88
# --- translated method: test88 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test88', 'PASSING', result)

# Test 24111
# --- translated method: test24111 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test24111', 'PASSING', result)

# Test 15315
# --- translated method: test15315 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test15315', 'PASSING', result)

# Test 30488
# --- translated method: test30488 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test30488', 'PASSING', result)

# Test 30339
# --- translated method: test30339 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch1, )
__record_result__('test30339', 'PASSING', result)

# Test 29871
# --- translated method: test29871 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test29871', 'PASSING', result)

# Test 14
# --- translated method: test14_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.reset()
stopWatch0.start()
string0 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test14', 'PASSING', result)

# Test 21349
# --- translated method: test21349 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
stopWatch0.suspend()
result = oracle_stop(stopWatch1, )
__record_result__('test21349', 'PASSING', result)

# Test 33370
# --- translated method: test33370 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test33370', 'PASSING', result)

# Test 2003
# --- translated method: test2003 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch0.suspend()
string0 = stopWatch1.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test2003', 'PASSING', result)

# Test 1063
# --- translated method: test1063 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test1063', 'PASSING', result)

# Test 29069
# --- translated method: test29069 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test29069', 'PASSING', result)

# Test 28449
# --- translated method: test28449 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test28449', 'PASSING', result)

# Test 33812
# --- translated method: test33812 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test33812', 'PASSING', result)

# Test 33518
# --- translated method: test33518 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test33518', 'PASSING', result)

# Test 34278
# --- translated method: test34278 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34278', 'PASSING', result)

# Test 3605
# --- translated method: test3605 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test3605', 'PASSING', result)

# Test 827
# --- translated method: test827 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test827', 'PASSING', result)

# Test 35539
# --- translated method: test35539 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test35539', 'PASSING', result)

# Test 34085
# --- translated method: test34085 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34085', 'PASSING', result)

# Test 35240
# --- translated method: test35240 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test35240', 'PASSING', result)

# Test 34895
# --- translated method: test34895 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34895', 'PASSING', result)

# Test 54
# --- translated method: test54_dup1 ---
stopWatch0 = StopWatch()
string0 = stopWatch0.toString()
stopWatch0.start()
stopWatch0.split()
result = oracle_stop(stopWatch0, )
__record_result__('test54', 'PASSING', result)

# Test 12
# --- translated method: test12_dup2 ---
stopWatch0 = StopWatch()
long0 = stopWatch0.getTime()
long1 = stopWatch0.getTime()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test12', 'PASSING', result)

# Test 34661
# --- translated method: test34661 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34661', 'PASSING', result)

# Test 34660
# --- translated method: test34660 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test34660', 'PASSING', result)

# Test 32305
# --- translated method: test32305 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test32305', 'PASSING', result)

# Test 34345
# --- translated method: test34345 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34345', 'PASSING', result)

# Test 3484
# --- translated method: test3484 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
string0 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test3484', 'PASSING', result)

# Test 1832
# --- translated method: test1832 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test1832', 'PASSING', result)

# Test 160
# --- translated method: test160 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test160', 'PASSING', result)

# Test 36756
# --- translated method: test36756 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test36756', 'PASSING', result)

# Test 34469
# --- translated method: test34469 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test34469', 'PASSING', result)

# Test 36667
# --- translated method: test36667 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test36667', 'PASSING', result)

# Test 72
# --- translated method: test72 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test72', 'PASSING', result)

# Test 30871
# --- translated method: test30871 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.stop()
result = oracle_stop(stopWatch0, )
__record_result__('test30871', 'PASSING', result)

# Test 29539
# --- translated method: test29539 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
stopWatch1 = StopWatch()
stopWatch1.start()
stopWatch1.suspend()
result = oracle_stop(stopWatch1, )
__record_result__('test29539', 'PASSING', result)

# Test 24741
# --- translated method: test24741 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test24741', 'PASSING', result)

# Test 1823
# --- translated method: test1823 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
long0 = stopWatch0.getTime()
long1 = stopWatch0.getTime()
result = oracle_stop(stopWatch0, )
__record_result__('test1823', 'PASSING', result)

# Test 166
# --- translated method: test166 ---
stopWatch0 = StopWatch()
stopWatch0.start()
long0 = stopWatch0.getTime()
string0 = stopWatch0.toString()
result = oracle_stop(stopWatch0, )
__record_result__('test166', 'PASSING', result)

# Test 22634
# --- translated method: test22634 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch1.start()
string1 = stopWatch0.toString()
stopWatch1.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test22634', 'PASSING', result)

# Test 32266
# --- translated method: test32266 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test32266', 'PASSING', result)

# Test 34248
# --- translated method: test34248 ---
stopWatch0 = StopWatch()
stopWatch0.start()
string0 = stopWatch0.toString()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test34248', 'PASSING', result)

# Test 32032
# --- translated method: test32032 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test32032', 'PASSING', result)

# Test 2689
# --- translated method: test2689 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test2689', 'PASSING', result)

# Test 4
# --- translated method: test4_dup1 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test4', 'PASSING', result)

# Test 35918
# --- translated method: test35918 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35918', 'PASSING', result)

# Test 35710
# --- translated method: test35710 ---
stopWatch0 = StopWatch()
stopWatch1 = StopWatch()
stopWatch1.start()
result = oracle_stop(stopWatch1, )
__record_result__('test35710', 'PASSING', result)

# Test 32669
# --- translated method: test32669 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test32669', 'PASSING', result)

# Test 35126
# --- translated method: test35126 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35126', 'PASSING', result)

# Test 34625
# --- translated method: test34625 ---
stopWatch0 = StopWatch()
stopWatch0.start()
stopWatch0.suspend()
result = oracle_stop(stopWatch0, )
__record_result__('test34625', 'PASSING', result)

# Test 35883
# --- translated method: test35883 ---
stopWatch0 = StopWatch()
stopWatch0.start()
result = oracle_stop(stopWatch0, )
__record_result__('test35883', 'PASSING', result)
