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

from org.apache.commons.math.analysis.function import Abs
from org.apache.commons.math.analysis.function import Acos
from org.apache.commons.math.analysis.function import Acosh
from org.apache.commons.math.analysis.function import Asinh
from org.apache.commons.math.analysis.function import Atanh
# from org.apache.commons.math.analysis.function import Cosh
# from org.apache.commons.math.analysis.function import Exp
from org.apache.commons.math.analysis.function import Floor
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
from org.apache.commons.math.util import OpenIntToDoubleHashMap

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
# Test 3065
# --- translated method: test3065 ---
openMapRealVector0 = OpenMapRealVector(938)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector0.getDistance(openMapRealVector1)
realVector0 = openMapRealVector1.combineToSelf(JDouble(938), 1342.8280608039427, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.hashCode()
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3065', 'PASSING', result)

# Test 8765
# --- translated method: test8765 ---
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
doubleArray0[5] = double3
double5 = Double(JDouble(doubleArray0[5]))
doubleArray0[6] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAdd(0)
openMapRealVector0.unitize()
realMatrix0 = openMapRealVector0.outerProduct(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray1 = JArray(JDouble)(9)
doubleArray1[0] = (-1.0)
doubleArray1[1] = 718.0
doubleArray1[2] = JDouble(doubleArray0[2])
doubleArray1[3] = 1.0E-12
doubleArray1[4] = JDouble(0)
doubleArray1[5] = JDouble(doubleArray0[4])
doubleArray1[6] = 1.0
doubleArray1[3] = JDouble(doubleArray0[5])
arrayRealVector0 = ArrayRealVector(doubleArray1)
#boolean0 = openMapRealVector1.isDefaultValue(JDouble(doubleArray0[6]))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8765', 'PASSING', result)

# Test 6213
# --- translated method: test6213 ---
openMapRealVector0 = OpenMapRealVector(124)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract((-1420.3111)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(1.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
ulp0 = Ulp()
doubleArray0 = openMapRealVector1.toArray()
openMapRealVector3 = JObject(openMapRealVector1.map(ulp0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector0.set(0.0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6213', 'PASSING', result)

# Test 4645
# --- translated method: test4645 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.add(openMapRealVector1)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4645', 'PASSING', result)

# Test 507
# --- translated method: test507 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(2)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(JDouble(doubleArray0[0]))
doubleArray0[1] = double1
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[0]))
doubleArray1 = openMapRealVector0.toArray()
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.add(openMapRealVector1)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test507', 'PASSING', result)

# Test 7674
# --- translated method: test7674 ---
openMapRealVector0 = OpenMapRealVector(32, 587, 32)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(32)
double0 = openMapRealVector2.getDistance(openMapRealVector1)
openMapRealVector3 = JObject(openMapRealVector2.combineToSelf(JDouble(32), 1.8046576215357955, openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 2702.66
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
doubleArray1 = JArray(JClass("java.lang.Double"))(8)
doubleArray1[0] = JObject(2702.66, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(2702.66, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test7674', 'PASSING', result)

# Test 6163
# --- translated method: test6163 ---
openMapRealVector0 = OpenMapRealVector(32, 587, 32)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(32)
double0 = openMapRealVector2.getDistance(openMapRealVector1)
openMapRealVector3 = JObject(openMapRealVector2.combineToSelf(JDouble(32), 1.8046576215357955, openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = 2702.66
openMapRealVector4 = openMapRealVector3.append(doubleArray0)
openMapRealVector4.setEntry(32, 61.0)
doubleArray1 = JArray(JClass("java.lang.Double"))(8)
doubleArray1[0] = JObject(2702.66, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[4] = JObject(2702.66, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6163', 'PASSING', result)

# Test 8972
# --- translated method: test8972 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 2300.3059508073
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
boolean0 = openMapRealVector1.isInfinite()
openMapRealVector2 = openMapRealVector0.ebeMultiply(openMapRealVector1)
double0 = openMapRealVector0.getL1Norm()
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = OpenMapRealVector()
openMapRealVector5 = openMapRealVector2.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
# openMapRealVector_OpenMapEntry0 = openMapRealVector0.OpenMapEntry(JObject(None, JClass("java.util.Iterator")))
openMapRealVector6 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8972', 'PASSING', result)

# Test 5906
# --- translated method: test5906 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = Double(587)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double0
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[4] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(587)
doubleArray0[5] = double1
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = double0
doubleArray0[8] = double0
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-0.09088450866185192))
int0 = openMapRealVector2.hashCode()
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = JObject(openMapRealVector3.mapSubtractToSelf(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArray(JDouble)(1)
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1.toArray(), 286)
openMapRealVector7 = OpenMapRealVector(doubleArray1)
openMapRealVector8 = JObject(openMapRealVector3.projection(openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5906', 'PASSING', result)

# Test 9178
# --- translated method: test9178 ---
openMapRealVector0 = OpenMapRealVector()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9178', 'PASSING', result)

# Test 7752
# --- translated method: test7752 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 2300.3059508073
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
boolean0 = openMapRealVector1.isInfinite()
openMapRealVector2 = openMapRealVector0.ebeMultiply(openMapRealVector1)
double0 = openMapRealVector0.getL1Norm()
iterator0 = openMapRealVector2.sparseIterator()
realVector0 = openMapRealVector1.mapSubtract(1.0E-12)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test7752', 'PASSING', result)

# Test 4644
# --- translated method: test4644 ---
openMapRealVector0 = OpenMapRealVector(608, 587, 608)
openMapRealVector1 = JObject(openMapRealVector0.mapMultiply(587), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = Double(587)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double0
doubleArray0[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[2] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[3] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[4] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(587)
doubleArray0[5] = double1
doubleArray0[6] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray0[7] = double0
doubleArray0[8] = double0
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-0.09088450866185192))
int0 = openMapRealVector2.hashCode()
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = JObject(openMapRealVector3.mapSubtractToSelf(1.0E-12), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArray(JDouble)(1)
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = OpenMapRealVector(openMapRealVector1.toArray(), 286)
openMapRealVector7 = OpenMapRealVector(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4644', 'PASSING', result)

# Test 2845
# --- translated method: test2845 ---
openIntToDoubleHashMap0 = OpenIntToDoubleHashMap()
openIntToDoubleHashMap1 = OpenIntToDoubleHashMap()
double0 = openIntToDoubleHashMap1.put(250, 0.0)
openIntToDoubleHashMap_Iterator0 = openIntToDoubleHashMap0.iterator()
double1 = openIntToDoubleHashMap1.put(0, 1.3142483127013853)
double2 = openIntToDoubleHashMap1.remove(0)
openIntToDoubleHashMap_Iterator1 = openIntToDoubleHashMap1.iterator()
openIntToDoubleHashMap2 = OpenIntToDoubleHashMap()
double3 = openIntToDoubleHashMap2.put(111, Double.NaN)
openIntToDoubleHashMap3 = OpenIntToDoubleHashMap(250)
double4 = openIntToDoubleHashMap3.remove(0)
double5 = openIntToDoubleHashMap2.get(111)
openIntToDoubleHashMap4 = OpenIntToDoubleHashMap((-802.4773691))
openIntToDoubleHashMap5 = OpenIntToDoubleHashMap(351.54032)
openIntToDoubleHashMap6 = OpenIntToDoubleHashMap(Double.NaN)
boolean0 = openIntToDoubleHashMap6.containsKey(250)
openIntToDoubleHashMap_Iterator1.advance()
doubleArray0 = JArray(JClass("java.lang.Double"))(3)
double6 = Double(250)
doubleArray0[0] = double6
double7 = Double((-3797.1))
doubleArray0[1] = double7
double8 = Double(Double.NaN)
doubleArray0[2] = double8
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2845', 'PASSING', result)

# Test 2519
# --- translated method: test2519 ---
object0 = Object()
openMapRealVector0 = OpenMapRealVector(608, 608)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0.toArray(), 608)
log0 = Log()
realVector0 = openMapRealVector0.mapToSelf(log0)
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = JDouble(608)
doubleArray0[1] = (-1275.924278561)
doubleArray0[2] = JDouble(2040)
doubleArray0[3] = 1.0E-12
doubleArray0[4] = JDouble(2040)
doubleArray0[5] = 1.0E-12
doubleArray0[6] = 1.0E-12
doubleArray0[7] = 1.0E-12
openMapRealVector2 = openMapRealVector0.append(doubleArray0)
openMapRealVector3 = OpenMapRealVector(openMapRealVector0.toArray(), 286)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test2519', 'PASSING', result)

# Test 1838
# --- translated method: test1838 ---
openMapRealVector0 = OpenMapRealVector(2)
openMapRealVector1 = OpenMapRealVector(2, 2)
openMapRealVector2 = OpenMapRealVector(2, 2008)
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
object0 = Object()
boolean0 = openMapRealVector3.equals(object0)
double0 = Double((-3593.9))
realVector0 = openMapRealVector0.add(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test1838', 'PASSING', result)

# Test 14732
# --- translated method: test14732 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2051.0346)
openMapRealVector1 = OpenMapRealVector(32)
openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12)
openMapRealVector2.unitize()
openMapRealVector3 = OpenMapRealVector((-1869), 1.0E-12)
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4.setSubVector(32, doubleArray0)
openMapRealVector5 = OpenMapRealVector(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test14732', 'PASSING', result)

# Test 12611
# --- translated method: test12611 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 595.163
openMapRealVector0 = OpenMapRealVector(doubleArray0, 595.163)
openMapRealVector1 = openMapRealVector0.unitVector()
realVector0 = openMapRealVector1.combineToSelf(595.163, (-1.0), doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtractToSelf(595.163), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = openMapRealVector2.mapAdd(608.7792565984)
arrayRealVector0 = ArrayRealVector()
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, doubleArray0)
arrayRealVector3 = ArrayRealVector(arrayRealVector2, arrayRealVector0)
arrayRealVector4 = ArrayRealVector(arrayRealVector2, arrayRealVector1)
arrayRealVector5 = ArrayRealVector(arrayRealVector0, arrayRealVector2)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12611', 'PASSING', result)

# Test 6079
# --- translated method: test6079 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[1] = 92.1
openMapRealVector0 = OpenMapRealVector(doubleArray0, 92.1)
openMapRealVector1 = JObject(openMapRealVector0.combineToSelf(0.0, (-8.0E298), doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
arrayRealVector0 = JObject(openMapRealVector1.add(doubleArray0), JClass("org.apache.commons.math.linear.ArrayRealVector"))
arrayRealVector1 = ArrayRealVector(doubleArray0, arrayRealVector0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6079', 'PASSING', result)

# Test 2503
# --- translated method: test2503 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray1 = JArray(JDouble)(2)
doubleArray1[0] = (-1.0)
doubleArray1[1] = (-1.0)
double0 = (-1726.35204625)
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-1726.35204625))
openMapRealVector1 = openMapRealVector0.mapAdd(1316.0)
realVector0 = openMapRealVector1.add(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getL1Norm()
arrayRealVector0 = ArrayRealVector(doubleArray1, doubleArray0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, doubleArray1)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2503', 'PASSING', result)

# Test 1571
# --- translated method: test1571 ---
doubleArray0 = JArray(JDouble)(15)
doubleArray0[0] = 1.0
doubleArray0[2] = 0.0
doubleArray0[3] = (-431.33741792956187)
openMapRealVector0 = OpenMapRealVector(doubleArray0, (-431.33741792956187))
openMapRealVector1 = JObject(openMapRealVector0.mapMultiplyToSelf((-431.33741792956187)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.combineToSelf(0.0952233225107193, (-8.0E298), doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = JArray(JDouble)(5)
doubleArray1[0] = 1.0
openMapRealVector3 = openMapRealVector0.ebeMultiply(openMapRealVector2)
openMapRealVector4 = JObject(openMapRealVector0.projection(openMapRealVector3), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1[1] = 0.0
double0 = openMapRealVector3.getNorm()
int0 = 31
openMapRealVector5 = OpenMapRealVector(31, 13, 1971.619)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1571', 'PASSING', result)

# Test 1221
# --- translated method: test1221 ---
doubleArray0 = JArray(JDouble)(5)
openMapRealVector0 = OpenMapRealVector()
openMapRealVector1 = OpenMapRealVector(0, 1559, (-1945.12178735))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1221', 'PASSING', result)

# Test 18677
# --- translated method: test18677 ---
doubleArray0 = JArray(JDouble)(6)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18677', 'PASSING', result)

# Test 9914
# --- translated method: test9914_dup1 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = JDouble(38)
doubleArray0[1] = JDouble(38)
doubleArray0[2] = JDouble(38)
doubleArray0[3] = JDouble(38)
doubleArray0[4] = JDouble(38)
doubleArray0[5] = JDouble(38)
doubleArray0[6] = JDouble(38)
doubleArray0[7] = JDouble(38)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 38.0)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9914', 'PASSING', result)

# Test 3871
# --- translated method: test3871 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble(0)
doubleArray0[1] = JDouble(0)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3871', 'PASSING', result)

# Test 2877
# --- translated method: test2877 ---
doubleArray0 = JArray(JDouble)(2)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2877', 'PASSING', result)

# Test 742
# --- translated method: test742 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(7)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(0.08371849358081818)
doubleArray0[1] = double1
double2 = Double(0.08371849358081818)
doubleArray0[2] = double2
double3 = Double((-551.0696815513096))
doubleArray0[3] = double3
double4 = Double(3296.69746)
doubleArray0[4] = double4
doubleArray1 = JArray(JDouble)(4)
doubleArray1[0] = JDouble(doubleArray0[4])
doubleArray1[1] = 0.08371849358081818
doubleArray1[2] = 3296.69746
doubleArray1[3] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test742', 'PASSING', result)

# Test 12719
# --- translated method: test12719 ---
doubleArray0 = JArray(JDouble)(1)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1553.1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
iterator0 = openMapRealVector0.iterator()
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector2)
floor0 = Floor()
openMapRealVector3 = openMapRealVector2.ebeMultiply(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
openMapRealVector5 = openMapRealVector0.copy()
openMapRealVector6 = JObject(openMapRealVector0.projection(openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double1 = Double(1.0E-12)
int0 = openMapRealVector4.hashCode()
double2 = Double(1.0E-12)
openMapRealVector7 = openMapRealVector1.unitVector()
openMapRealVector8 = OpenMapRealVector(openMapRealVector1)
openMapRealVector9 = JObject(openMapRealVector5.mapSubtractToSelf((-1293.4655870207018)), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double3 = openMapRealVector2.getSparsity()
openMapRealVector10 = openMapRealVector1.projection(doubleArray0)
openMapRealMatrix0 = JObject(openMapRealVector2.outerProduct(openMapRealVector9), JClass("org.apache.commons.math.linear.OpenMapRealMatrix"))
openMapRealVector11 = openMapRealVector0.append(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
double4 = openMapRealVector2.getLInfDistance(doubleArray0)
openMapRealVector12 = openMapRealVector7.mapAdd(1.0E-12)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector10, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12719', 'PASSING', result)

# Test 12713
# --- translated method: test12713 ---
doubleArray0 = JArray(JDouble)(1)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
openMapRealVector1 = JObject(openMapRealVector0.mapSubtract(1553.1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
iterator0 = openMapRealVector0.iterator()
openMapRealVector2 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector2)
floor0 = Floor()
openMapRealVector3 = openMapRealVector2.ebeMultiply(openMapRealVector0)
openMapRealVector4 = openMapRealVector3.mapAdd(1.0E-12)
openMapRealVector5 = openMapRealVector0.copy()
openMapRealVector6 = JObject(openMapRealVector0.projection(openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test12713', 'PASSING', result)

# Test 8257
# --- translated method: test8257 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
realVector0 = openMapRealVector0.mapSubtractToSelf(0)
double0 = Double(0.19999954120254515)
double1 = Double(1.0E-12)
int0 = openMapRealVector0.getMaxIndex()
openMapRealVector0.set(62)
openMapRealVector1 = openMapRealVector0.append(doubleArray0)
double2 = openMapRealVector1.getL1Norm()
double3 = Double((-2464.9485461))
openMapRealVector1.setSubVector(61, realVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(realVector0)
doubleArray1 = JArray(JDouble)(7)
doubleArray1[0] = (-2464.9485461)
openMapRealVector3 = openMapRealVector1.mapAdd(1.0E-12)
openMapRealVector4 = OpenMapRealVector(doubleArray1, 0.19999954120254515)
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test8257', 'PASSING', result)

# Test 5253
# --- translated method: test5253 ---
doubleArray0 = JArray(JDouble)(1)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1553.1)
realVector0 = openMapRealVector0.mapSubtract(1553.1)
iterator0 = openMapRealVector0.iterator()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
double0 = openMapRealVector0.dotProduct(openMapRealVector1)
floor0 = Floor()
openMapRealVector2 = openMapRealVector1.ebeMultiply(openMapRealVector0)
openMapRealVector3 = openMapRealVector2.mapAdd(1.0E-12)
arrayRealVector0 = ArrayRealVector(doubleArray0)
realVector1 = openMapRealVector3.combine(1.0E-12, 2296.65135356247, JObject(arrayRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = OpenMapRealVector(doubleArray0, 1.0E-12)
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5253', 'PASSING', result)

# Test 3688
# --- translated method: test3688 ---
int0 = 62
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector1 = openMapRealVector0.projection(doubleArray0)
openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1)
openMapRealVector0.setSubVector(0, doubleArray0)
int1 = 1165
openMapRealVector3 = OpenMapRealVector(0, 1165)
double0 = openMapRealVector1.dotProduct(openMapRealVector0)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
double1 = openMapRealVector3.getL1Distance(openMapRealVector4)
openMapRealVector5 = OpenMapRealVector(doubleArray0)
boolean2 = openMapRealVector5.isInfinite()
double2 = openMapRealVector0.getEntry(0)
double3 = openMapRealVector4.getLInfDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector4, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3688', 'PASSING', result)

# Test 1689
# --- translated method: test1689 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(0.0)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
double1 = Double(1.0E-12)
double2 = Double(1862.9603428620887)
double3 = Double(JDouble(doubleArray0[0]))
double4 = Double(36.99506)
openMapRealVector1 = openMapRealVector0.mapAdd(0.0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1689', 'PASSING', result)

# Test 531
# --- translated method: test531 ---
openMapRealVector0 = OpenMapRealVector(62, 62)
boolean0 = openMapRealVector0.isNaN()
doubleArray0 = openMapRealVector0.getData()
openMapRealVector1 = openMapRealVector0.projection(doubleArray0)
openMapRealVector0.setSubVector(0, doubleArray0)
openMapRealVector2 = OpenMapRealVector(0, 1165)
double0 = openMapRealVector1.dotProduct(openMapRealVector0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
double1 = openMapRealVector2.getL1Distance(openMapRealVector3)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
boolean2 = openMapRealVector4.isInfinite()
double2 = openMapRealVector0.getEntry(0)
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test531', 'PASSING', result)

# Test 10072
# --- translated method: test10072 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 720.8381054251839
double0 = Double(720.8381054251839)
double1 = Double(720.8381054251839)
double2 = Double(720.8381054251839)
double3 = Double(720.8381054251839)
double4 = Double(720.8381054251839)
doubleArray1 = JArray(JClass("java.lang.Double"))(5)
doubleArray1[0] = double1
double5 = Double.valueOf(720.8381054251839)
doubleArray1[1] = double5
doubleArray1[2] = double0
doubleArray1[3] = JObject(720.8381054251839, JClass("java.lang.Double"))
doubleArray1[4] = double3
openMapRealVector0 = OpenMapRealVector(doubleArray1)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
double6 = openMapRealVector1.getL1Norm()
double7 = openMapRealVector1.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test10072', 'PASSING', result)

# Test 4106
# --- translated method: test4106 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(6)
double0 = Double(0.0)
doubleArray0[0] = double0
double1 = Double(0.0)
doubleArray0[1] = double1
double2 = Double(0.0)
doubleArray0[2] = double2
double3 = Double(1.0)
doubleArray0[3] = double3
double4 = Double(JDouble(doubleArray0[3]))
doubleArray0[4] = double4
double5 = Double((-2556.5626))
doubleArray0[5] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4106', 'PASSING', result)

# Test 2389
# --- translated method: test2389 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = (-1.0)
doubleArray0[1] = 8169132.319096361
doubleArray0[2] = 2094.0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1861.486459527787)
arrayRealVector0 = ArrayRealVector(openMapRealVector0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(arrayRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2389', 'PASSING', result)

# Test 1063
# --- translated method: test1063 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(74.157300959)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector2 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double2 = openMapRealVector0.getDistance(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1063', 'PASSING', result)

# Test 8734
# --- translated method: test8734 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[0] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8734', 'PASSING', result)

# Test 8726
# --- translated method: test8726 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getMinIndex()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8726', 'PASSING', result)

# Test 8584
# --- translated method: test8584 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray1 = JArray(JDouble)(6)
doubleArray1[0] = 5513.807168514966
doubleArray1[1] = 31.9884537
doubleArray1[3] = (-2208.13735967)
doubleArray1[4] = (-2208.13735967)
doubleArray1[5] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray1)
sinc0 = Sinc()
realVector0 = openMapRealVector0.mapMultiply((-344.069597063681))
openMapRealVector1 = openMapRealVector0.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getDimension()
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test8584', 'PASSING', result)

# Test 8158
# --- translated method: test8158 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8158', 'PASSING', result)

# Test 4569
# --- translated method: test4569 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4569', 'PASSING', result)

# Test 3361
# --- translated method: test3361 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[0] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3361', 'PASSING', result)

# Test 2993
# --- translated method: test2993 ---
openMapRealVector0 = OpenMapRealVector(713, 104, 104)
arrayRealVector0 = ArrayRealVector(0)
arrayRealVector1 = ArrayRealVector(arrayRealVector0, openMapRealVector0)
arrayRealVector2 = ArrayRealVector(arrayRealVector1, arrayRealVector0)
openMapRealVector1 = openMapRealVector0.append(JObject(arrayRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getMinIndex()
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = JDouble(104)
doubleArray0[1] = JDouble(0)
doubleArray0[2] = JDouble(104)
sinc0 = Sinc()
openMapRealVector2 = OpenMapRealVector(arrayRealVector2)
realVector0 = openMapRealVector2.map(sinc0)
openMapRealVector3 = JObject(openMapRealVector0.mapMultiply(104.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2993', 'PASSING', result)

# Test 5559
# --- translated method: test5559 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(3)
double0 = Double((-1141.38))
doubleArray0[0] = double0
double1 = Double((-1141.38))
doubleArray0[1] = double1
double2 = Double(5.5682249974119644E-5)
doubleArray0[2] = double2
openMapRealVector0 = OpenMapRealVector(doubleArray0, JDouble(doubleArray0[2]))
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.subtract(openMapRealVector1)
doubleArray1 = JArray(JDouble)(3)
doubleArray1[0] = 1.0E-12
doubleArray1[1] = JDouble(doubleArray0[0])
doubleArray1[2] = 5.5682249974119644E-5
openMapRealVector3 = openMapRealVector2.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
int0 = openMapRealVector0.getDimension()
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5559', 'PASSING', result)

# Test 19878
# --- translated method: test19878 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
openMapRealVector2 = JObject(openMapRealVector1.combine((-1820.2), 2204.68, openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = JObject(openMapRealVector3.add(openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector8 = openMapRealVector7.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE
openMapRealVector9 = OpenMapRealVector(doubleArray0)
openMapRealVector10 = OpenMapRealVector(doubleArray0)
openMapRealVector11 = openMapRealVector0.unitVector()
openMapRealVector12 = JObject(realVector0.add(openMapRealVector10), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector12, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19878', 'PASSING', result)

# Test 19505
# --- translated method: test19505 ---
doubleArray0 = JArray(JDouble)(2)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = JObject(openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector()
boolean0 = openMapRealVector2.equals(openMapRealVector3)
openMapRealVector4 = OpenMapRealVector(doubleArray0)
openMapRealVector5 = JObject(openMapRealVector0.add(openMapRealVector2), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector5.subtract(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = openMapRealVector2.append(doubleArray0)
openMapRealVector8 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19505', 'PASSING', result)

# Test 17878
# --- translated method: test17878 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
openMapRealVector2 = JObject(openMapRealVector1.combine((-1820.2), 2204.68, openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
openMapRealVector4 = openMapRealVector0.copy()
openMapRealVector5 = JObject(openMapRealVector3.add(openMapRealVector1), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector6 = openMapRealVector3.append(doubleArray0)
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector8 = openMapRealVector7.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = OpenMapRealVector.DEFAULT_ZERO_TOLERANCE
openMapRealVector9 = OpenMapRealVector(doubleArray0)
openMapRealVector10 = OpenMapRealVector(doubleArray0)
openMapRealVector11 = JObject(realVector0.add(openMapRealVector10), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector11, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test17878', 'PASSING', result)

# Test 2352
# --- translated method: test2352 ---
double0 = Double(220)
double1 = Double(2814.122884)
double2 = Double((-18))
double3 = Double(414.37092371)
double4 = Double(3294198.0)
double5 = Double(2814.122884)
doubleArray0 = JArray(JClass("java.lang.Double"))(9)
doubleArray0[0] = double2
doubleArray0[1] = double2
doubleArray0[2] = double3
doubleArray0[3] = double3
double6 = Double(2814.122884)
doubleArray0[4] = double6
double7 = Double(414.37092371)
doubleArray0[5] = double7
doubleArray0[6] = double1
doubleArray0[7] = double3
doubleArray0[8] = double5
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2352', 'PASSING', result)

# Test 1914
# --- translated method: test1914 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 0.0
doubleArray0[1] = 2204.68
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2204.68)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
realVector0 = openMapRealVector0.combine(1.0E-12, 1.0E-12, doubleArray0)
boolean0 = openMapRealVector0.equals(openMapRealVector1)
double0 = openMapRealVector0.getDistance(doubleArray0)
realVector1 = openMapRealVector0.mapSubtract(1.1730463525082348E-7)
openMapRealVector2 = openMapRealVector0.mapAddToSelf(1936.17)
result = oracle_ebeMultiply(openMapRealVector0, doubleArray0)
__record_result__('test1914', 'PASSING', result)

# Test 1579
# --- translated method: test1579 ---
int0 = (-16)
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = JDouble((-16))
doubleArray0[1] = JDouble((-16))
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf((-308.615))
realVector0 = None
openMapRealVector2 = OpenMapRealVector(doubleArray0, (-16.0))
openMapRealVector3 = OpenMapRealVector(openMapRealVector2)
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1579', 'PASSING', result)

# Test 1212
# --- translated method: test1212 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162)
openMapRealVector2 = OpenMapRealVector(5, 5, 1.0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1212', 'PASSING', result)

# Test 1090
# --- translated method: test1090 ---
doubleArray0 = JArray(JDouble)(5)
double0 = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(2085.45)
realVector0 = None
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1090', 'PASSING', result)

# Test 719
# --- translated method: test719 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(718.53547162)
int0 = 5
openMapRealVector2 = OpenMapRealVector(5, 5, 1.0)
openMapRealVector3 = OpenMapRealVector(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test719', 'PASSING', result)

# Test 6106
# --- translated method: test6106 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 247.047859
doubleArray0[1] = 247.047859
openMapRealVector0 = OpenMapRealVector(doubleArray0, 247.047859)
acos0 = Acos()
double0 = acos0.value(247.047859)
openMapRealVector1 = JObject(openMapRealVector0.map(acos0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = JObject(openMapRealVector0.mapSubtract(247.047859), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double1 = openMapRealVector1.dotProduct(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector0.append(openMapRealVector1)
openMapRealVector4 = JObject(openMapRealVector1.mapSubtractToSelf(0.0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
doubleArray1 = openMapRealVector0.toArray()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6106', 'PASSING', result)

# Test 3256
# --- translated method: test3256 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 247.047859
doubleArray0[1] = 2841.21988
doubleArray0[2] = 2841.21988
doubleArray0[3] = 584.816204569
doubleArray0[4] = (-1468.8805194526974)
doubleArray0[5] = (-395.176374387375)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1875.05171688299)
acos0 = Acos()
double0 = acos0.value(247.047859)
realVector0 = openMapRealVector0.map(acos0)
realMatrix0 = openMapRealVector0.outerProduct(doubleArray0)
int0 = openMapRealVector0.getMinIndex()
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test3256', 'PASSING', result)

# Test 2912
# --- translated method: test2912 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1294.016266386546)
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.6
doubleArray0[4] = 1007.33759
doubleArray0[5] = (-898.6172148219)
doubleArray0[6] = 1.501450012019846
doubleArray0[7] = (-2133.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 1.501450012019846)
openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, doubleArray0)
__record_result__('test2912', 'PASSING', result)

# Test 1228
# --- translated method: test1228 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double((-1090.37275994))
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = openMapRealVector0.copy()
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector0.getL1Distance(openMapRealVector1)
doubleArray1 = openMapRealVector2.getData()
double2 = openMapRealVector2.getDistance(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector2.cosine(doubleArray1)
openMapRealVector3 = openMapRealVector1.mapAdd(1126.524762)
double4 = openMapRealVector3.dotProduct(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector4 = openMapRealVector2.ebeMultiply(openMapRealVector3)
double5 = openMapRealVector4.getNorm()
doubleArray2 = openMapRealVector4.toArray()
double6 = openMapRealVector3.getL1Distance(doubleArray1)
realVector0 = openMapRealVector1.add(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector2.subtract(doubleArray1)
realVector1 = openMapRealVector4.mapSubtract(1.0)
double7 = openMapRealVector0.dotProduct(JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector1.append(openMapRealVector5)
realVector2 = openMapRealVector6.mapSubtractToSelf(1.0)
doubleArray3 = openMapRealVector3.toArray()
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test1228', 'PASSING', result)

# Test 1174
# --- translated method: test1174 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[0] = (-1294.016266386546)
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.625
doubleArray0[4] = 1007.33759
doubleArray0[5] = (-898.6172148219)
doubleArray0[6] = 0.0
doubleArray0[7] = (-2133.0)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = openMapRealVector0.ebeMultiply(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector0, doubleArray0)
__record_result__('test1174', 'PASSING', result)

# Test 1024
# --- translated method: test1024 ---
doubleArray0 = JArray(JDouble)(6)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector0.dotProduct(openMapRealVector1)
double1 = openMapRealVector1.getL1Distance(openMapRealVector0)
realVector0 = openMapRealVector0.mapSubtract(0.1428571343421936)
double2 = openMapRealVector1.dotProduct(realVector0)
openMapRealVector2 = OpenMapRealVector()
realVector1 = openMapRealVector1.mapSubtractToSelf((-3210.60286098))
doubleArray1 = openMapRealVector1.toArray()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test1024', 'PASSING', result)

# Test 3765
# --- translated method: test3765 ---
doubleArray0 = JArray(JDouble)(4)
openMapRealVector0 = OpenMapRealVector(doubleArray0, (-1883.25289))
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
double0 = openMapRealVector1.getNorm()
openMapRealVector2 = openMapRealVector0.mapAdd(0.0)
realVector0 = openMapRealVector0.mapDivideToSelf(1218.077747364)
openMapRealVector3 = openMapRealVector2.mapAddToSelf(1600.0)
openMapRealVector4 = openMapRealVector0.mapAddToSelf(0.14285714285714285)
doubleArray1 = JArray(JClass("java.lang.Double"))(6)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[1] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[2] = JObject(1.0E-12, JClass("java.lang.Double"))
double1 = Double(1.0E-12)
doubleArray1[3] = double1
doubleArray1[4] = JObject(1.0E-12, JClass("java.lang.Double"))
doubleArray1[5] = JObject(1.0E-12, JClass("java.lang.Double"))
openMapRealVector5 = OpenMapRealVector(doubleArray1, JDouble(doubleArray1[2]))
double2 = openMapRealVector5.getLInfNorm()
double3 = openMapRealVector5.getLInfNorm()
openMapRealVector6 = OpenMapRealVector(openMapRealVector3)
openMapRealVector7 = openMapRealVector0.ebeMultiply(openMapRealVector4)
openMapRealVector8 = OpenMapRealVector((-992))
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3765', 'PASSING', result)

# Test 19153
# --- translated method: test19153 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArray(JDouble)(1)
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
boolean0 = openMapRealVector3.isInfinite()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(2339, 2339)
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector5, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19153', 'PASSING', result)

# Test 19150
# --- translated method: test19150 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArray(JDouble)(1)
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector5, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19150', 'PASSING', result)

# Test 19053
# --- translated method: test19053 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArray(JDouble)(1)
double1 = openMapRealVector1.getDistance(doubleArray1)
openMapRealVector2 = JObject(openMapRealVector0.mapSubtract(23.049349020695757), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector3 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector2.hashCode()
openMapRealVector4 = openMapRealVector1.append(doubleArray1)
int1 = openMapRealVector4.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector5 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector6 = openMapRealVector1.append(JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
int2 = 2339
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector5, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector6, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19053', 'PASSING', result)

# Test 18891
# --- translated method: test18891 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(23.049349020695757)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 23.049349020695757)
openMapRealVector1 = openMapRealVector0.unitVector()
doubleArray1 = JArray(JDouble)(1)
double1 = openMapRealVector1.getDistance(doubleArray1)
realVector0 = openMapRealVector0.mapSubtract(23.049349020695757)
openMapRealVector2 = OpenMapRealVector(doubleArray0)
openMapRealVector3 = openMapRealVector1.append(doubleArray1)
int0 = openMapRealVector3.getMinIndex()
double2 = openMapRealVector0.getL1Norm()
openMapRealVector4 = openMapRealVector0.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector5 = openMapRealVector1.append(realVector0)
int1 = 2339
openMapRealVector6 = OpenMapRealVector(2339, 2339)
openMapRealVector7 = OpenMapRealVector(JObject(openMapRealVector6, JClass("org.apache.commons.math.linear.RealVector")))
double3 = openMapRealVector0.getL1Distance(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector5, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18891', 'PASSING', result)

# Test 18279
# --- translated method: test18279 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double(22.334276615587896)
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 22.334276615587896)
openMapRealVector1 = openMapRealVector0.unitVector()
openMapRealVector2 = openMapRealVector0.mapAdd((-2786.0))
doubleArray1 = JArray(JDouble)(1)
double1 = openMapRealVector1.getDistance(doubleArray1)
openMapRealVector3 = JObject(openMapRealVector0.mapSubtract(22.334276615587896), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector4 = OpenMapRealVector(doubleArray0)
arrayRealVector0 = JObject(openMapRealVector3.add(doubleArray1), JClass("org.apache.commons.math.linear.ArrayRealVector"))
openMapRealVector4.set(2964)
openMapRealVector5 = openMapRealVector1.append(doubleArray1)
openMapRealVector6 = openMapRealVector3.append(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector7 = OpenMapRealVector(openMapRealVector2)
openMapRealVector0.set(1.0E-12)
double2 = openMapRealVector7.getL1Distance(openMapRealVector6)
double3 = openMapRealVector7.getNorm()
openMapRealVector6.set((-1.0))
openMapRealVector8 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector9 = openMapRealVector3.ebeMultiply(openMapRealVector2)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector4, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18279', 'PASSING', result)

# Test 18647
# --- translated method: test18647 ---
openMapRealVector0 = OpenMapRealVector()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18647', 'PASSING', result)

# Test 18059
# --- translated method: test18059 ---
openMapRealVector0 = OpenMapRealVector()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18059', 'PASSING', result)

# Test 10448
# --- translated method: test10448 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(5)
double0 = Double((-5355.844857))
doubleArray0[0] = double0
double1 = Double(0.0)
doubleArray0[1] = double1
double2 = Double(0.0)
doubleArray0[2] = double2
doubleArray1 = JArray(JDouble)(9)
doubleArray1[0] = (-1840.75)
doubleArray1[1] = 1747.8518
doubleArray1[2] = JDouble(doubleArray0[1])
doubleArray1[3] = JDouble(doubleArray0[0])
doubleArray1[4] = 0.0
doubleArray1[5] = JDouble(doubleArray0[2])
doubleArray1[6] = 0.0
doubleArray1[7] = JDouble(doubleArray0[0])
doubleArray1[8] = (-5355.844857)
openMapRealVector0 = OpenMapRealVector(doubleArray1, (-5355.844857))
realVector0 = openMapRealVector0.mapMultiplyToSelf(0.0)
openMapRealVector1 = openMapRealVector0.append(realVector0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test10448', 'PASSING', result)

# Test 9656
# --- translated method: test9656 ---
openMapRealVector0 = OpenMapRealVector()
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test9656', 'PASSING', result)

# Test 7343
# --- translated method: test7343 ---
doubleArray0 = JArray(JClass("java.lang.Double"))(1)
double0 = Double((-993.9097))
doubleArray0[0] = double0
openMapRealVector0 = OpenMapRealVector(doubleArray0, 2924.848562516657)
openMapRealVector1 = OpenMapRealVector(doubleArray0)
doubleArray1 = openMapRealVector1.toArray()
double1 = openMapRealVector0.getDistance(openMapRealVector1)
int0 = openMapRealVector1.hashCode()
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test7343', 'PASSING', result)

# Test 92
# --- translated method: test92 ---
openMapRealVector0 = OpenMapRealVector()
int0 = 0
openMapRealVector1 = OpenMapRealVector(openMapRealVector0.toArray(), 0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test92', 'PASSING', result)

# Test 13831
# --- translated method: test13831 ---
openMapRealVector0 = OpenMapRealVector(1)
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = JDouble(1)
doubleArray0[1] = 1.0E-12
abs0 = Abs()
openMapRealVector1 = JObject(openMapRealVector0.mapToSelf(abs0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test13831', 'PASSING', result)

# Test 13371
# --- translated method: test13371 ---
int0 = 1
openMapRealVector0 = OpenMapRealVector(1)
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = JDouble(1)
doubleArray0[1] = 1.0E-12
abs0 = Abs()
openMapRealVector1 = JObject(openMapRealVector0.mapToSelf(abs0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test13371', 'PASSING', result)

# Test 13162
# --- translated method: test13162 ---
openMapRealVector0 = OpenMapRealVector(536, 536)
realVector0 = openMapRealVector0.mapSubtractToSelf(536)
result = oracle_ebeMultiply(openMapRealVector0, realVector0)
__record_result__('test13162', 'PASSING', result)

# Test 18272
# --- translated method: test18272 ---
openMapRealVector0 = OpenMapRealVector(15, 15, 1156.89254067)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(1156.89254067)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test18272', 'PASSING', result)

# Test 13730
# --- translated method: test13730 ---
openMapRealVector0 = OpenMapRealVector(15, 15, 15)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(JDouble(15))
arrayRealVector0 = ArrayRealVector(15)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test13730', 'PASSING', result)

# Test 10680
# --- translated method: test10680 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
double0 = (-1669.377)
doubleArray0[2] = (-1669.377)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test10680', 'PASSING', result)

# Test 8616
# --- translated method: test8616 ---
double0 = 1156.89254067
openMapRealVector0 = OpenMapRealVector(15, 15, 1156.89254067)
openMapRealVector1 = openMapRealVector0.mapAddToSelf(15)
openMapRealVector2 = openMapRealVector1.append(1156.89254067)
arrayRealVector0 = ArrayRealVector(15)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test8616', 'PASSING', result)

# Test 3171
# --- translated method: test3171 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
doubleArray0[2] = 12.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test3171', 'PASSING', result)

# Test 532
# --- translated method: test532 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 1.0
doubleArray0[1] = 1387.23667
doubleArray0[2] = 12.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
int0 = openMapRealVector0.hashCode()
openMapRealVector1 = OpenMapRealVector(doubleArray0)
openMapRealVector2 = OpenMapRealVector(openMapRealVector0)
openMapRealVector3 = openMapRealVector0.add(openMapRealVector2)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test532', 'PASSING', result)

# Test 68
# --- translated method: test68 ---
int0 = 811
openMapRealVector0 = OpenMapRealVector(811, 811)
openMapRealVector1 = OpenMapRealVector(811)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test68', 'PASSING', result)

# Test 6654
# --- translated method: test6654 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 4.503599627370522E15
doubleArray0[1] = 4.503599627370522E15
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(1195, 1195, 4.503599627370522E15)
openMapRealVector2 = openMapRealVector1.mapAdd(1195)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6654', 'PASSING', result)

# Test 5737
# --- translated method: test5737 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
double0 = openMapRealVector1.getNorm()
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5737', 'PASSING', result)

# Test 5056
# --- translated method: test5056 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 4.503599627370496E15
doubleArray0[1] = 4.503599627370496E15
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(1223, 1223, 4.503599627370496E15)
openMapRealVector2 = openMapRealVector1.mapAdd(1223)
result = oracle_ebeMultiply(openMapRealVector2, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test5056', 'PASSING', result)

# Test 6833
# --- translated method: test6833 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
double0 = openMapRealVector1.getNorm()
openMapRealVector2 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6833', 'PASSING', result)

# Test 6111
# --- translated method: test6111 ---
doubleArray0 = JArray(JDouble)(1)
doubleArray0[0] = 783.24016579
openMapRealVector0 = OpenMapRealVector(doubleArray0, 783.24016579)
openMapRealVector1 = openMapRealVector0.ebeDivide(doubleArray0)
openMapRealVector2 = openMapRealVector1.mapAddToSelf(1.0E-12)
openMapRealVector3 = JObject(openMapRealVector2.projection(openMapRealVector0), JClass("org.apache.commons.math.linear.OpenMapRealVector"))
double0 = openMapRealVector2.getSparsity()
doubleArray1 = JArray(JClass("java.lang.Double"))(1)
doubleArray1[0] = JObject(1.0E-12, JClass("java.lang.Double"))
arrayRealVector0 = ArrayRealVector(doubleArray1)
openMapRealVector4 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
boolean0 = openMapRealVector4.isInfinite()
openMapRealVector5 = OpenMapRealVector(doubleArray1)
result = oracle_ebeMultiply(openMapRealVector3, JObject(openMapRealVector2, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test6111', 'PASSING', result)

# Test 2288
# --- translated method: test2288 ---
doubleArray0 = JArray(JDouble)(2)
doubleArray0[0] = 1657.021854096366
doubleArray0[1] = 575.51778188679
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(doubleArray0, 1657.021854096366)
openMapRealVector2 = OpenMapRealVector(openMapRealVector1)
openMapRealVector3 = OpenMapRealVector(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector3, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2288', 'PASSING', result)

# Test 2042
# --- translated method: test2042 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 402.42189588622733
doubleArray0[1] = 402.42189588622733
doubleArray0[2] = (-765.40214)
doubleArray0[3] = 1.1430250008909141E-8
doubleArray0[4] = (-2748.78274980166)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 402.42189588622733)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2042', 'PASSING', result)

# Test 94
# --- translated method: test94 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[0] = 402.42189588622733
doubleArray0[1] = 0.0
doubleArray0[2] = (-765.40214)
doubleArray0[3] = 1.1430250008909141E-8
doubleArray0[4] = (-2748.78274980166)
openMapRealVector0 = OpenMapRealVector(doubleArray0, 0.0)
openMapRealVector1 = OpenMapRealVector(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test94', 'PASSING', result)

# Test 15260
# --- translated method: test15260 ---
doubleArray0 = JArray(JDouble)(13)
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
doubleArray0[10] = (-2864.340618347)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test15260', 'PASSING', result)

# Test 19238
# --- translated method: test19238 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[0] = 0.0
doubleArray0[1] = (-2864.340618347)
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector0, JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test19238', 'PASSING', result)

# Test 6775
# --- translated method: test6775 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector1, doubleArray0)
__record_result__('test6775', 'PASSING', result)

# Test 4929
# --- translated method: test4929 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
openMapRealVector3 = openMapRealVector2.ebeMultiply(doubleArray0)
openMapRealVector3.unitize()
arrayRealVector0 = ArrayRealVector(openMapRealVector1)
openMapRealVector4 = OpenMapRealVector(doubleArray0, 64.18847173)
openMapRealVector5 = openMapRealVector4.subtract(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector1.getL1Distance(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector5, doubleArray0)
__record_result__('test4929', 'PASSING', result)

# Test 4395
# --- translated method: test4395 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test4395', 'PASSING', result)

# Test 3441
# --- translated method: test3441 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
doubleArray0[3] = (-2864.340618347)
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
openMapRealVector3 = openMapRealVector1.ebeMultiply(doubleArray0)
openMapRealVector3.unitize()
arrayRealVector0 = ArrayRealVector(openMapRealVector2)
openMapRealVector4 = openMapRealVector1.subtract(JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
double1 = openMapRealVector4.getL1Distance(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector1, doubleArray0)
__record_result__('test3441', 'PASSING', result)

# Test 2652
# --- translated method: test2652 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
doubleArray0[2] = 0.0
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
openMapRealVector2 = openMapRealVector0.ebeMultiply(JObject(openMapRealVector1, JClass("org.apache.commons.math.linear.RealVector")))
double0 = openMapRealVector2.getL1Distance(doubleArray0)
result = oracle_ebeMultiply(openMapRealVector1, doubleArray0)
__record_result__('test2652', 'PASSING', result)

# Test 2554
# --- translated method: test2554 ---
doubleArray0 = JArray(JDouble)(4)
doubleArray0[0] = 64.18847173
doubleArray0[1] = 0.0
doubleArray0[2] = 1382.0962169847512
openMapRealVector0 = OpenMapRealVector(doubleArray0)
openMapRealVector1 = OpenMapRealVector(openMapRealVector0)
result = oracle_ebeMultiply(openMapRealVector1, JObject(openMapRealVector0, JClass("org.apache.commons.math.linear.RealVector")))
__record_result__('test2554', 'PASSING', result)
