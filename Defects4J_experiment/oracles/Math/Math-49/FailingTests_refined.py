import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Math-49b-bundle"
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

from org.apache.commons.math.analysis.function import Asinh
from org.apache.commons.math.analysis.function import Atanh
# from org.apache.commons.math.analysis.function import Cosh
# from org.apache.commons.math.analysis.function import Exp
# from org.apache.commons.math.analysis.function import Floor
from org.apache.commons.math.analysis.function import Gaussian
# from org.apache.commons.math.analysis.function import HarmonicOscillator
from org.apache.commons.math.analysis.function import Inverse
from org.apache.commons.math.analysis.function import Log
# from org.apache.commons.math.analysis.function import Log1p
# from org.apache.commons.math.analysis.function import Logistic
# from org.apache.commons.math.analysis.function import Logit
# from org.apache.commons.math.analysis.function import Power
# from org.apache.commons.math.analysis.function import Rint
from org.apache.commons.math.analysis.function import Sigmoid
from org.apache.commons.math.analysis.function import Sinc
# from org.apache.commons.math.analysis.function import Sqrt
# from org.apache.commons.math.analysis.function import Tanh
from org.apache.commons.math.analysis.function import Ulp
from org.apache.commons.math.linear import ArrayRealVector
#from org.apache.commons.math.linear import OpenMapRealMatrix
from org.apache.commons.math.linear import OpenMapRealVector
#from org.apache.commons.math.linear import RealMatrix
from org.apache.commons.math.linear import RealVector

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

# Test 9133
# --- translated method: test9133 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = (-1.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-1.0))
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(doubleArray1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector2.toArray(), 3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9133', 'FAILING', result)

# Test 12344
# --- translated method: test12344 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = 0.036
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, 0.036)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
int0 = openMapRealVector0.getDimension()
openMapRealVector2 = OpenMapRealVector(doubleArray1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector2.toArray(), 3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12344', 'FAILING', result)

# Test 8423
# --- translated method: test8423 ---
openMapRealVector0 = OpenMapRealVector(2433)
openMapRealVector0.set((-2768.05))
arrayRealVector0 = ArrayRealVector(2433)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8423', 'FAILING', result)

# Test 12995
# --- translated method: test12995 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.54)
doubleArray0[3] = 0.036
doubleArray1 = JArray(JClass("java.lang.Double"))(3)
doubleArray1[0] = JObject(0.036, JClass("java.lang.Double"))
doubleArray1[1] = JObject((-1428.54), JClass("java.lang.Double"))
doubleArray1[2] = JObject((-1428.54), JClass("java.lang.Double"))
openMapRealVector0 = OpenMapRealVector(doubleArray1, 0.036)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray1, 0.036)
openMapRealVector2 = OpenMapRealVector(doubleArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12995', 'FAILING', result)

# Test 2399
# --- translated method: test2399 ---
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = (-1878.989013616)
doubleArray0[1] = 0.036
doubleArray0[2] = (-1428.53599003)
doubleArray0[3] = (-1.0)
doubleArray0[4] = 292.8674978026
doubleArray0[5] = 428.491955737
doubleArray0[6] = (-1146.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 428.491955737)
asinh0 = Asinh()
realVector0 = openMapRealVector0.map(asinh0)
openMapRealVector0.setEntry(1, 670.982485936)
int0 = openMapRealVector0.getMinIndex()
arrayRealVector0 = ArrayRealVector(1, 0.036)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test2399', 'FAILING', result)

# Test 8607
# --- translated method: test8607 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
double0 = Double(0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
double2 = Double(JDouble(doubleArray0[0]))
doubleArray0[2] = double2
double3 = Double(JDouble(doubleArray0[1]))
doubleArray0[3] = double3
double4 = Double(1.0)
doubleArray0[4] = double4
double5 = Double(1.0)
doubleArray0[5] = double5
double6 = Double(JDouble(doubleArray0[5]))
doubleArray0[6] = double6
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAdd(0)
openMapRealVector2 = openMapRealVector0.mapAddToSelf(JDouble(doubleArray0[0]))
iterator0 = openMapRealVector0.sparseIterator()
realVector0 = openMapRealVector1.add(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArray(JDouble)(1)
doubleArray1[0] = JDouble(doubleArray0[5])
openMapRealVector3 = openMapRealVector2.append(doubleArray1)
openMapRealVector4 = openMapRealVector1.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5.set(JDouble(doubleArray0[4]))
double7 = openMapRealVector2.getNorm()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector5, realVector0)
__record_result__('test8607', 'FAILING', result)

# Test 8517
# --- translated method: test8517 ---
openMapRealVector0 = OpenMapRealVector(124)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-1420.3111)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
ulp0 = Ulp()
double0 = ulp0.value(2728.0)
doubleArray0 = openMapRealVector1.toArray()
openMapRealVector2 = JObject(openMapRealVector1.map(ulp0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector0.set((-0.25220642884976113))
openMapRealVector3 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector3.cosine(doubleArray0)
double2 = ulp0.value(4.547473508864641E-13)
openMapRealVector4 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8517', 'FAILING', result)

# Test 8630
# --- translated method: test8630 ---
openMapRealVector0 = OpenMapRealVector(144)
openMapRealVector1 = OpenMapRealVector(144, 144)
realVector0 = openMapRealVector0.mapMultiply(144)
double0 = realVector0.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(realVector0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8630', 'FAILING', result)

# Test 8763
# --- translated method: test8763 ---
openMapRealVector0 = OpenMapRealVector(127)
openMapRealVector1 = openMapRealVector0.mapAdd(127)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8763', 'FAILING', result)

# Test 1768
# --- translated method: test1768 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(6)
double0 = Double(1766.354374721)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
double2 = Double(1.0E-12)
doubleArray0[2] = double2
double3 = Double(0.0)
doubleArray0[3] = double3
double4 = Double(JDouble(doubleArray0[1]))
doubleArray0[4] = double4
double5 = Double(1.0E-12)
doubleArray0[5] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1768', 'FAILING', result)

# Test 9942
# --- translated method: test9942 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
openMapRealVector2 = openMapRealVector1.append((-1549.1285786))
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
boolean0 = openMapRealVector0.equals(openMapRealVector3)
openMapRealVector4 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9942', 'FAILING', result)

# Test 9631
# --- translated method: test9631 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
openMapRealVector3 = OpenMapRealVector((-562), (-562), 1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9631', 'FAILING', result)

# Test 10022
# --- translated method: test10022 ---
openMapRealVector0 = OpenMapRealVector(0)
openMapRealVector1 = openMapRealVector0.append(JDouble(0))
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = OpenMapRealVector()
openMapRealVector4 = openMapRealVector3.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test10022', 'FAILING', result)

# Test 6778
# --- translated method: test6778 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(608)
doubleArray0 = JArray(JDouble)(18)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 0.4342944622039795
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector()
openMapRealVector5 = openMapRealVector1.append(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6778', 'FAILING', result)

# Test 9914
# --- translated method: test9914 ---
openMapRealVector0 = OpenMapRealVector(594, 594, 594)
openMapRealVector1 = openMapRealVector0.mapAdd(594)
openMapRealVector2 = openMapRealVector1.ebeDivide(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2.unitize()
openMapRealVector3 = openMapRealVector1.subtract(openMapRealVector1)
openMapRealVector4 = OpenMapRealVector(openMapRealVector3.toArray(), 594)
openMapRealVector5 = OpenMapRealVector(250, 111, 1.0E-12)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9914', 'FAILING', result)

# Test 9446
# --- translated method: test9446 ---
openMapRealVector0 = OpenMapRealVector(129, 129, 129)
openMapRealVector1 = openMapRealVector0.mapAdd(129)
openMapRealVector2 = openMapRealVector1.subtract(openMapRealVector0)
object0 = Object()
openMapRealVector3 = OpenMapRealVector((-562))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9446', 'FAILING', result)

# Test 4345
# --- translated method: test4345 ---
openMapRealVector0 = OpenMapRealVector(0)
openMapRealVector1 = OpenMapRealVector(61, 61, 0)
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = JDouble(0)
doubleArray0[2] = 1.0E-12
openMapRealVector2 = openMapRealVector1.append(doubleArray0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector(openMapRealVector3.toArray(), 2390)
openMapRealVector5 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4345', 'FAILING', result)

# Test 12072
# --- translated method: test12072 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JClass("java.lang.Double"))(8)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1087.9011)
doubleArray0[4] = double0
doubleArray0[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double1 = Double.valueOf(715.5201)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12072', 'FAILING', result)

# Test 11806
# --- translated method: test11806 ---
openMapRealVector0 = OpenMapRealVector(0)
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 3128.6086776240577
doubleArray0[2] = 3128.6086776240577
doubleArray0[3] = 1.0E-12
doubleArray0[6] = 1.0E-12
openMapRealVector1 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = ArrayRealVector(doubleArray0, False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test11806', 'FAILING', result)

# Test 4360
# --- translated method: test4360 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(2, 2)
openMapRealVector2 = OpenMapRealVector(2, 1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
object0 = Object()
openMapRealVector5 = OpenMapRealVector(25)
boolean0 = openMapRealVector1.equals(openMapRealVector5)
double0 = Double((-732.170373479))
realVector0 = openMapRealVector3.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4360', 'FAILING', result)

# Test 12019
# --- translated method: test12019 ---
openMapRealVector0 = OpenMapRealVector(2)
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble(2)
doubleArray0[1] = JDouble(2)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = ArrayRealVector()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12019', 'FAILING', result)

# Test 14925
# --- translated method: test14925 ---
doubleArray0 = JArray(JDouble)(8)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 555.1418)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(840.8178)
openMapRealVector2 = openMapRealVector1.copy()
openMapRealVector1.unitize()
openMapRealVector3 = OpenMapRealVector(openMapRealVector0.toArray(), 47)
openMapRealVector4 = openMapRealVector1.append(openMapRealVector3)
openMapRealVector5 = openMapRealVector1.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test14925', 'FAILING', result)

# Test 12455
# --- translated method: test12455 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct(arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(arrayRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12455', 'FAILING', result)

# Test 13097
# --- translated method: test13097 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct(arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(arrayRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test13097', 'FAILING', result)

# Test 13322
# --- translated method: test13322 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct(arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test13322', 'FAILING', result)

# Test 15577
# --- translated method: test15577 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector4 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
openMapRealVector3 = openMapRealVector2.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealMatrix0 = JObject(openMapRealVector3.outerProduct(arrayRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test15577', 'FAILING', result)

# Test 5264
# --- translated method: test5264 ---
doubleArray0 = JArray(JDouble)(5)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(1002.362970089495)
openMapRealVector1.unitize()
openMapRealVector2 = OpenMapRealVector(2147082461, 7.368E300)
openMapRealVector3 = openMapRealVector2.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5264', 'FAILING', result)

# Test 14188
# --- translated method: test14188 ---
doubleArray0 = JArray(JDouble)(5)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 5.0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(5.0)
openMapRealVector1.unitize()
openMapRealVector2 = openMapRealVector1.append(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test14188', 'FAILING', result)

# Test 16372
# --- translated method: test16372 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 0.0
doubleArray0[0] = (-11.992011487405346)
doubleArray0[2] = (-1543.326)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
realVector0 = openMapRealVector0.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.mapAdd(0.0)
openMapRealVector3 = OpenMapRealVector(realVector0)
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector2.append(doubleArray0)
openMapRealVector3.set(1.0E-12)
openMapRealVector6 = OpenMapRealVector((-2366), 2433)
openMapRealVector7 = openMapRealVector4.ebeMultiply(doubleArray0)
iterator0 = openMapRealVector4.sparseIterator()
double0 = Double(1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test16372', 'FAILING', result)

# Test 18258
# --- translated method: test18258 ---
doubleArray0 = JArray(JDouble)(3)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1597.9168585648492)
doubleArray1[1] = double0
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[6] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray1)
boolean0 = openMapRealVector3.isNaN()
realVector0 = openMapRealVector2.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = openMapRealVector1.getData()
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector4.set((-1505.751))
openMapRealVector5 = OpenMapRealVector(doubleArray2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector5, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18258', 'FAILING', result)

# Test 17235
# --- translated method: test17235 ---
doubleArray0 = JArray(JDouble)(3)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
double0 = Double(1597.9168585648492)
doubleArray1[1] = double0
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[6] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray1)
realVector0 = openMapRealVector2.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = openMapRealVector1.getData()
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector4.set((-1505.751))
openMapRealVector5 = OpenMapRealVector(doubleArray2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector5, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test17235', 'FAILING', result)

# Test 18041
# --- translated method: test18041 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[2] = 0.0
doubleArray0[1] = 0.0
doubleArray0[2] = (-1543.326)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = JObject(openMapRealVector0.add(openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = openMapRealVector0.getData()
openMapRealVector2.set(0.0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
openMapRealVector3.set(3086.652)
openMapRealVector5 = openMapRealVector2.mapAddToSelf((-171.979674884499))
openMapRealVector6 = openMapRealVector2.copy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18041', 'FAILING', result)

# Test 17922
# --- translated method: test17922 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[4] = 6.283185307179586
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiplyToSelf(1282.46494323497), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.add(openMapRealVector1)
openMapRealVector4 = openMapRealVector0.mapAddToSelf(1282.46494323497)
int0 = openMapRealVector3.getMaxIndex()
openMapRealVector5 = openMapRealVector2.ebeMultiply(openMapRealVector2)
openMapRealVector6 = openMapRealVector5.append(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector2.subtract(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1.set(943.3781825838228)
openMapRealVector8 = openMapRealVector2.subtract(openMapRealVector4)
openMapRealMatrix0 = JObject(openMapRealVector8.outerProduct(openMapRealVector4), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector9 = JObject(openMapRealVector2.add(openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector10 = openMapRealVector8.append(doubleArray0)
openMapRealVector11 = OpenMapRealVector(1, 1.0E-12)
boolean0 = openMapRealVector0.isNaN()
openMapRealVector12 = OpenMapRealVector(doubleArray0)
openMapRealVector13 = JObject(openMapRealVector2.projection(openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector14 = OpenMapRealVector(JObject(openMapRealVector8, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector15 = openMapRealVector14.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test17922', 'FAILING', result)

# Test 15670
# --- translated method: test15670 ---
doubleArray0 = JArray(JDouble)(6)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.getMaxValue()
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector1.ebeMultiply(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1.set(1597.9168585648492)
openMapRealVector0.setSubVector(0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
arrayRealVector0 = ArrayRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector1.append(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.projection(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2.set(441)
double1 = openMapRealVector4.getL1Distance(openMapRealVector1)
openMapRealVector5 = openMapRealVector2.copy()
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = openMapRealVector1.append(openMapRealVector2)
openMapRealVector8 = openMapRealVector2.copy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test15670', 'FAILING', result)

# Test 3694
# --- translated method: test3694 ---
openMapRealVector0 = OpenMapRealVector(38)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-3940.34558650609)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArray(JDouble)(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3694', 'FAILING', result)

# Test 8182
# --- translated method: test8182 ---
openMapRealVector0 = OpenMapRealVector(38)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8182', 'FAILING', result)

# Test 12514
# --- translated method: test12514 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isInfinite()
openMapRealVector1 = openMapRealVector0.mapAdd(1901.9077742213728)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
atanh0 = Atanh()
realVector0 = openMapRealVector2.map(atanh0)
double0 = openMapRealVector2.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector1.mapAdd(1901.9077742213728)
double1 = openMapRealVector3.getLInfNorm()
double2 = openMapRealVector3.getLInfDistance(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12514', 'FAILING', result)

# Test 12483
# --- translated method: test12483 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
double0 = Double(62)
openMapRealVector1 = openMapRealVector0.mapAdd(1899.3135653851639)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12483', 'FAILING', result)

# Test 5060
# --- translated method: test5060 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector0.setSubVector(0, doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector0)
openMapRealVector1 = openMapRealVector0.mapAdd(1899.428227707)
openMapRealVector2 = OpenMapRealVector(doubleArray0, 0.15)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5060', 'FAILING', result)

# Test 16026
# --- translated method: test16026 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(Integer.MAX_VALUE)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double8 = openMapRealVector0.getDistance(openMapRealVector2)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test16026', 'FAILING', result)

# Test 15973
# --- translated method: test15973 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
int0 = openMapRealVector0.getMaxIndex()
openMapRealVector1.unitize()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test15973', 'FAILING', result)

# Test 14135
# --- translated method: test14135 ---
double0 = Double(0.0)
double1 = Double((-566.0))
double2 = Double(1.0E-12)
double3 = Double(1.0E-12)
double4 = Double(551.9581850479)
double5 = Double(1.0E-12)
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
doubleArray0[0] = double5
doubleArray0[1] = double1
double6 = Double(2456.5318)
doubleArray0[2] = double6
doubleArray0[3] = double2
doubleArray0[4] = double4
doubleArray0[5] = double2
double7 = Double.valueOf(2453.9941)
doubleArray0[6] = double7
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector1.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArray(JDouble)(9)
doubleArray1[0] = 1.0E-12
doubleArray1[1] = 1.0E-12
doubleArray1[2] = 1.0E-12
doubleArray1[3] = 2456.5318
doubleArray1[4] = 2453.9941
doubleArray1[5] = 551.9581850479
doubleArray1[6] = 1.0E-12
doubleArray1[7] = 1.0E-12
doubleArray1[8] = JDouble(doubleArray0[0])
realMatrix0 = openMapRealVector0.outerProduct(doubleArray1)
double8 = openMapRealVector1.dotProduct(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test14135', 'FAILING', result)

# Test 3461
# --- translated method: test3461 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 720.8381054251839
double0 = Double(4907.3273774027)
double1 = Double(720.8381054251839)
double2 = Double(600.0)
double3 = Double(720.8381054251839)
double4 = Double(600.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(7)
doubleArray1[0] = double1
doubleArray1[1] = double2
doubleArray1[2] = double3
doubleArray1[3] = double1
doubleArray1[4] = double1
doubleArray1[5] = double2
doubleArray1[6] = double4
openMapRealVector0 = OpenMapRealVector(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(JDouble(doubleArray1[2]))
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
double5 = openMapRealVector0.cosine(realVector0)
openMapRealVector1 = OpenMapRealVector(doubleArray1)
openMapRealVector2 = OpenMapRealVector(doubleArray1, (-1505.0))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, realVector0)
__record_result__('test3461', 'FAILING', result)

# Test 15412
# --- translated method: test15412 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JClass("java.lang.Double"))(4)
doubleArray0[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0)
int0 = openMapRealVector2.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test15412', 'FAILING', result)

# Test 6241
# --- translated method: test6241 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[6] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
doubleArray0[7] = (-503.8260805925833)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
realVector0 = openMapRealVector0.map(sinc0)
realVector1 = realVector0.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector1 = OpenMapRealVector(doubleArray0, 835.652)
openMapRealVector2 = openMapRealVector0.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector1.getDimension()
openMapRealVector3 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector4 = openMapRealVector3.subtract(realVector0)
int1 = openMapRealVector1.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6241', 'FAILING', result)

# Test 7888
# --- translated method: test7888 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[4] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapMultiply(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, 1.0E-12)
double0 = openMapRealVector2.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector4.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test7888', 'FAILING', result)

# Test 4901
# --- translated method: test4901 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[4] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapMultiply(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0, 1.0E-12)
openMapRealVector4 = openMapRealVector0.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector4.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4901', 'FAILING', result)

# Test 3661
# --- translated method: test3661 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 0.0
doubleArray0[1] = 31.9884537
doubleArray0[2] = 0.0
doubleArray0[3] = (-2208.13735967)
doubleArray0[6] = 68.77
doubleArray0[5] = 0.0
doubleArray0[6] = 5513.807168514966
doubleArray0[7] = (-503.8260805925833)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
sinc0 = Sinc()
openMapRealVector1 = JObject(openMapRealVector0.map(sinc0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(doubleArray0, 835.652)
openMapRealVector3 = openMapRealVector0.subtract(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector2.getDimension()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3661', 'FAILING', result)

# Test 22139
# --- translated method: test22139 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
int0 = arrayRealVector4.getMinIndex()
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test22139', 'FAILING', result)

# Test 20395
# --- translated method: test20395 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
#arrayRealVector3.checkVectorDimensions(arrayRealVector2)
realVector0 = openMapRealVector1.add(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test20395', 'FAILING', result)

# Test 20364
# --- translated method: test20364 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 1.0E-12
doubleArray0[1] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
doubleArray0[5] = 1652.8189512879076
doubleArray1 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(2639.997755705)
doubleArray1[0] = double0
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
arrayRealVector1 = ArrayRealVector(openMapRealVector0, arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2)
arrayRealVector4 = ArrayRealVector(arrayRealVector3, False)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test20364', 'FAILING', result)

# Test 21351
# --- translated method: test21351 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 0.011185636328051302
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
boolean0 = openMapRealVector0.equals(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = JObject(openMapRealVector3.add(openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector5 = openMapRealVector3.append(doubleArray0)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1)
openMapRealVector7 = openMapRealVector6.ebeMultiply(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector8 = openMapRealVector2.append(doubleArray0)
openMapRealVector9 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector10 = OpenMapRealVector(openMapRealVector9)
doubleArray1 = openMapRealVector10.toArray()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector10, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test21351', 'FAILING', result)

# Test 19510
# --- translated method: test19510 ---
openMapRealVector0 = OpenMapRealVector()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 1.0E-12
doubleArray0[2] = 1.0E-12
doubleArray0[3] = 1.0E-12
openMapRealVector1 = openMapRealVector0.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19510', 'FAILING', result)

# Test 2254
# --- translated method: test2254 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
boolean0 = openMapRealVector0.equals(openMapRealVector1)
double0 = openMapRealVector0.getDistance(doubleArray0)
double1 = openMapRealVector0.getDistance(doubleArray0)
openMapRealVector3 = openMapRealVector2.copy()
int0 = openMapRealVector0.hashCode()
double2 = openMapRealVector3.getL1Distance(doubleArray0)
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector4 = openMapRealVector1.ebeDivide(doubleArray1)
openMapRealVector5 = OpenMapRealVector(openMapRealVector0)
double3 = openMapRealVector4.dotProduct(openMapRealVector1)
inverse0 = Inverse()
openMapRealVector6 = JObject(openMapRealVector1.map(inverse0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector1.set(0.087)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2254', 'FAILING', result)

# Test 16391
# --- translated method: test16391 ---
doubleArray0 = JArray(JDouble)(12)
arrayRealVector0 = ArrayRealVector(doubleArray0)
openMapRealVector0 = OpenMapRealVector(arrayRealVector0)
openMapRealVector0.set((-1592.3011819524932))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test16391', 'FAILING', result)

# Test 16829
# --- translated method: test16829 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply(openMapRealVector1)
openMapRealVector5 = openMapRealVector2.append(0.0)
openMapRealVector6 = openMapRealVector4.ebeMultiply(openMapRealVector0)
double1 = openMapRealVector6.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
realVector0 = openMapRealVector1.mapMultiply((-866.5142581380591))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
realVector1 = openMapRealVector8.combine(1.0E-12, (-1864.5), JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
boolean1 = openMapRealVector7.isInfinite()
realVector2 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, realVector2)
__record_result__('test16829', 'FAILING', result)

# Test 16421
# --- translated method: test16421 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.51426)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply(openMapRealVector1)
openMapRealVector5 = openMapRealVector4.ebeMultiply(openMapRealVector0)
openMapRealVector6 = openMapRealVector5.subtract(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector5.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
openMapRealVector1.setSubVector(0, JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.mapMultiply((-866.51426))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
boolean0 = openMapRealVector7.isInfinite()
double3 = openMapRealVector3.getL1Norm()
realVector1 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector10 = openMapRealVector3.append(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, realVector1)
__record_result__('test16421', 'FAILING', result)

# Test 16162
# --- translated method: test16162 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1.0)
doubleArray0[1] = (-1.0)
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.75
doubleArray0[6] = (-120.858)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply(openMapRealVector1)
openMapRealVector5 = openMapRealVector2.append(0.0)
openMapRealVector6 = openMapRealVector4.ebeMultiply(openMapRealVector0)
double1 = openMapRealVector6.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector0.copy()
realVector0 = openMapRealVector7.combineToSelf(7.549789948768648E-8, (-120.858), JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
realVector1 = openMapRealVector1.mapMultiply((-866.5142581380591))
openMapRealVector8 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector7.getMaxValue()
boolean1 = openMapRealVector7.isInfinite()
realVector2 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector0.ebeDivide(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, realVector2)
__record_result__('test16162', 'FAILING', result)

# Test 3942
# --- translated method: test3942 ---
doubleArray0 = JArray(JDouble)(18)
doubleArray0[0] = 4.449022482034839E9
doubleArray0[1] = 8.809944349796622
doubleArray0[2] = 0.9996950644069149
openMapRealVector0 = OpenMapRealVector(doubleArray0, 8.809944349796622)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(0.9996950644069149), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = JObject(openMapRealVector0.mapDivideToSelf(8.809944349796622), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = openMapRealVector2.getLInfDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector0.unitize()
openMapRealVector4 = openMapRealVector1.add(openMapRealVector3)
boolean0 = openMapRealVector2.isNaN()
openMapRealVector5 = JObject(openMapRealVector0.mapMultiplyToSelf((-11.579929889)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.subtract(openMapRealVector5)
sigmoid0 = Sigmoid(1.0E-12, 0.9996950644069149)
univariateRealFunction0 = sigmoid0.derivative()
openMapRealVector7 = JObject(openMapRealVector0.mapToSelf(univariateRealFunction0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector8 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector9 = openMapRealVector8.mapAddToSelf(271)
double1 = openMapRealVector2.dotProduct(openMapRealVector0)
openMapRealVector10 = openMapRealVector0.projection(doubleArray0)
double2 = openMapRealVector10.getDistance(doubleArray0)
int0 = openMapRealVector10.hashCode()
openMapRealVector11 = OpenMapRealVector(271, 293, 293)
double3 = openMapRealVector9.getDistance(openMapRealVector11)
openMapRealVector12 = JObject(openMapRealVector8.projection(openMapRealVector9), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector13 = openMapRealVector8.add(openMapRealVector2)
boolean1 = openMapRealVector9.isInfinite()
doubleArray1 = openMapRealVector0.toArray()
double4 = openMapRealVector13.dotProduct(openMapRealVector0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector9, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3942', 'FAILING', result)

# Test 2233
# --- translated method: test2233 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1.0)
doubleArray0[1] = 0.0
doubleArray0[2] = (-1439.7449018638324)
doubleArray0[3] = (-866.5142581380591)
doubleArray0[4] = 0.0
doubleArray0[5] = 2282.753399819889
doubleArray0[6] = (-120.858)
doubleArray0[7] = (-1644.7057097472)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
double0 = openMapRealVector1.dotProduct(openMapRealVector2)
openMapRealVector3 = openMapRealVector2.unitVector()
openMapRealVector4 = openMapRealVector2.ebeMultiply(openMapRealVector1)
openMapRealVector5 = openMapRealVector4.ebeMultiply(openMapRealVector0)
double1 = openMapRealVector5.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector0.copy()
openMapRealVector1.setSubVector(0, JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector6.getMaxValue()
boolean1 = openMapRealVector6.isInfinite()
realVector0 = openMapRealVector4.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector1.getLInfDistance(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector0.getEntry(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector1, realVector0)
__record_result__('test2233', 'FAILING', result)

# Test 19505
# --- translated method: test19505_dup1 ---
double0 = Double((-1603.67796857))
doubleArray0 = JArray(JClass("java.lang.Double"))(5)
doubleArray0[0] = double0
doubleArray0[1] = doubleArray0[0]
doubleArray0[2] = double0
doubleArray0[3] = double0
doubleArray0[4] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1.997844754509471E-9)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, False)
openMapRealVector1 = openMapRealVector0.ebeMultiply(JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
realVector0 = openMapRealVector1.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
boolean0 = openMapRealVector1.isNaN()
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = openMapRealVector0.mapAdd((-1603.67796857))
openMapRealVector4 = JObject(openMapRealVector0.add(openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArray(JDouble)(9)
doubleArray1[0] = 1.0E-12
doubleArray1[1] = (-350.2)
openMapRealVector5 = OpenMapRealVector(doubleArray0, 1.0E-12)
openMapRealVector6 = openMapRealVector2.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray2 = JArray(JDouble)(4)
doubleArray2[0] = (-350.2)
doubleArray2[1] = 1.0E-12
doubleArray1[8] = 1.0E-12
doubleArray2[3] = 1814.0758
openMapRealVector7 = OpenMapRealVector(doubleArray2, (-350.2))
double1 = openMapRealVector7.getLInfDistance(doubleArray2)
openMapRealVector8 = openMapRealVector4.append(JObject(openMapRealVector7, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector8.hashCode()
openMapRealVector9 = OpenMapRealVector((-1252))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19505', 'FAILING', result)
