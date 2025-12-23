import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Math-22b-bundle"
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

# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from org.apache.commons.math3.distribution import AbstractRealDistribution
from org.apache.commons.math3.distribution import FDistribution
from org.apache.commons.math3.random import ISAACRandom
# from org.apache.commons.math3.random import JDKRandomGenerator
# from org.apache.commons.math3.random import MersenneTwister
# from org.apache.commons.math3.random import RandomGenerator
from org.apache.commons.math3.random import Well1024a
from org.apache.commons.math3.random import Well19937a
from org.apache.commons.math3.random import Well19937c
from org.apache.commons.math3.random import Well44497a
from org.apache.commons.math3.random import Well44497b
from org.apache.commons.math3.random import Well512a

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

from org.apache.commons.math3.distribution import AbstractRealDistribution
from org.apache.commons.math3.distribution import FDistribution
from org.apache.commons.math3.random import ISAACRandom
from org.apache.commons.math3.random import JDKRandomGenerator
from org.apache.commons.math3.random import MersenneTwister
#from org.apache.commons.math3.random import RandomGenerator
from org.apache.commons.math3.random import Well1024a
from org.apache.commons.math3.random import Well19937a
from org.apache.commons.math3.random import Well19937c
from org.apache.commons.math3.random import Well44497a
#from org.apache.commons.math3.random import Well44497b
from org.apache.commons.math3.random import Well512a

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
# Test 3226
# --- translated method: test3226 ---
double0 = 0.613389253616333
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double1 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double2 = fDistribution0.density((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density(1976.783199888482)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test3226', 'PASSING', result)

# Test 3005
# --- translated method: test3005 ---
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double0 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double1 = (-0.601803788604329)
double2 = fDistribution0.density((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density(1976.783199888482)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test3005', 'PASSING', result)

# Test 2789
# --- translated method: test2789 ---
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double0 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double1 = (-0.601803788604329)
double2 = fDistribution0.density((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density(1976.783199888482)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test2789', 'PASSING', result)

# Test 3032
# --- translated method: test3032 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = fDistribution1.density(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double1 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution1, 5.313260500894078E-10)
__record_result__('test3032', 'PASSING', result)

# Test 2736
# --- translated method: test2736 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = 941.0319802659808
double1 = fDistribution1.density(941.0319802659808)
long0 = JLong(0)
fDistribution1.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution1, 5.313260500894078E-10)
__record_result__('test2736', 'PASSING', result)

# Test 2327
# --- translated method: test2327 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = fDistribution1.density(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double1 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution1, 5.313260500894078E-10)
__record_result__('test2327', 'PASSING', result)

# Test 1484
# --- translated method: test1484 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
double0 = fDistribution1.cumulativeProbability((-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double1 = fDistribution1.density(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution1, 5.313260500894078E-10)
__record_result__('test1484', 'PASSING', result)

# Test 44
# --- translated method: test44 ---
fDistribution0 = FDistribution(1.987228872666507E-7, 1.987228872666507E-7, (-1924.36))
double0 = fDistribution0.density((-1183.018))
double1 = fDistribution0.density((-1924.36))
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.density(Double.POSITIVE_INFINITY)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(Double.NaN)
result = oracle_density(fDistribution0, 2760.4)
__record_result__('test44', 'PASSING', result)

# Test 40
# --- translated method: test40 ---
double0 = 502.89
double1 = 0.0
fDistribution0 = FDistribution(502.89, 502.89, 0.0)
double2 = fDistribution0.density(502.89)
double3 = fDistribution0.density(34.583202068008)
fDistribution0.reseedRandomGenerator(JLong(4577762542105553359))
double4 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, (-578.61755))
__record_result__('test40', 'PASSING', result)

# Test 26
# --- translated method: test26 ---
double0 = 2469.9
fDistribution0 = FDistribution(2469.9, 2469.9)
result = oracle_density(fDistribution0, 2469.9)
__record_result__('test26', 'PASSING', result)

# Test 1131
# --- translated method: test1131 ---
double0 = 98.31818692565744
double1 = 1.4403494631058154E207
fDistribution0 = FDistribution(98.31818692565744, 1.4403494631058154E207)
double2 = fDistribution0.density(98.31818692565744)
double3 = fDistribution0.density((-1493.13865))
double4 = fDistribution0.getSupportLowerBound()
double5 = fDistribution0.density(1.4403494631058154E207)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test1131', 'PASSING', result)

# Test 957
# --- translated method: test957 ---
fDistribution0 = FDistribution(98.31818692565744, 1.4403494631058154E207)
double0 = fDistribution0.density(98.31818692565744)
double1 = fDistribution0.density((-1493.13865))
double2 = fDistribution0.getSupportLowerBound()
double3 = fDistribution0.density(1.4403494631058154E207)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test957', 'PASSING', result)

# Test 1097
# --- translated method: test1097 ---
fDistribution0 = FDistribution(104.085589010206, 104.085589010206)
fDistribution1 = FDistribution(1.0, Double.NaN)
result = oracle_density(fDistribution1, 1.0)
__record_result__('test1097', 'PASSING', result)

# Test 272
# --- translated method: test272 ---
fDistribution0 = FDistribution(612.0250984, 612.0250984, 612.0250984)
result = oracle_density(fDistribution0, (JLong(-1)))
__record_result__('test272', 'PASSING', result)

# Test 3331
# --- translated method: test3331 ---
fDistribution0 = FDistribution(1.7636451721191406, 1.7636451721191406, 0.8623241480833466)
double0 = fDistribution0.density(0.8623241480833466)
double1 = fDistribution0.density(Double.POSITIVE_INFINITY)
double2 = fDistribution0.density(0.26687708975190133)
double3 = fDistribution0.getNumericalMean()
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(0))
result = oracle_density(fDistribution0, 6.348495814543874E-92)
__record_result__('test3331', 'PASSING', result)

# Test 1809
# --- translated method: test1809 ---
fDistribution0 = FDistribution(38.968935669894655, 499.0, 1.5)
fDistribution0.reseedRandomGenerator((JLong(-1182)))
fDistribution1 = FDistribution(499.0, 1.2604075080033292E50)
double0 = fDistribution1.density(9.157415190772628)
double1 = fDistribution1.density(499.0)
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double3 = fDistribution1.density(9.157415190772628)
double4 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution1, 1.0)
__record_result__('test1809', 'PASSING', result)

# Test 832
# --- translated method: test832 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
double0 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator((JLong(-1884)))
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 1.3561940859485342E-9)
__record_result__('test832', 'PASSING', result)

# Test 934
# --- translated method: test934 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
double0 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator((JLong(-1884)))
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(596))
result = oracle_density(fDistribution0, Double.NaN)
__record_result__('test934', 'PASSING', result)

# Test 679
# --- translated method: test679 ---
fDistribution0 = FDistribution(91.13844957, 91.13844957, 91.13844957)
long0 = JLong(2935890503282001226)
result = oracle_density(fDistribution0, 1.2493696959436675E-93)
__record_result__('test679', 'PASSING', result)

# Test 782
# --- translated method: test782 ---
well19937c0 = Well19937c(JLong(0))
fDistribution0 = FDistribution(well19937c0, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, JLong(0))
result = oracle_density(fDistribution0, 1329.338558290606)
__record_result__('test782', 'PASSING', result)

# Test 836
# --- translated method: test836 ---
fDistribution0 = FDistribution(0.5, 4340.4575860296, 4340.4575860296)
result = oracle_density(fDistribution0, 0.5)
__record_result__('test836', 'PASSING', result)

# Test 724
# --- translated method: test724 ---
fDistribution0 = FDistribution(3.466887271843006E138, 3.466887271843006E138, 3.466887271843006E138)
double0 = fDistribution0.density(3.466887271843006E138)
fDistribution0.reseedRandomGenerator((JLong(-800)))
double1 = fDistribution0.getDenominatorDegreesOfFreedom()
double2 = fDistribution0.getSupportUpperBound()
iSAACRandom0 = ISAACRandom((JLong(-800)))
double3 = 1850.0
fDistribution1 = FDistribution(iSAACRandom0, 1.0E-6, 3.466887271843006E138, 1850.0)
double4 = fDistribution0.density(Double.POSITIVE_INFINITY)
result = oracle_density(fDistribution1, Double.NaN)
__record_result__('test724', 'PASSING', result)

# Test 1754
# --- translated method: test1754 ---
double0 = 321.3213
fDistribution0 = FDistribution(321.3213, 1373.2369)
double1 = fDistribution0.density((-1.0))
double2 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
result = oracle_density(fDistribution0, 1.0E-6)
__record_result__('test1754', 'PASSING', result)

# Test 1977
# --- translated method: test1977 ---
double0 = 1460.2938319
double1 = Double.POSITIVE_INFINITY
fDistribution0 = FDistribution(1460.2938319, 1460.2938319, Double.POSITIVE_INFINITY)
result = oracle_density(fDistribution0, Double.POSITIVE_INFINITY)
__record_result__('test1977', 'PASSING', result)

# Test 114
# --- translated method: test114 ---
double0 = 321.3213
fDistribution0 = FDistribution(321.3213, 1373.2369)
double1 = fDistribution0.density((-1.0))
double2 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 0.007716519237479304)
__record_result__('test114', 'PASSING', result)

# Test 953
# --- translated method: test953 ---
fDistribution0 = FDistribution(1021.184966903218, 1021.184966903218, (-1499.442267480355))
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-2002.8))
double2 = fDistribution0.density(1333.85)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
boolean0 = fDistribution0.isSupportConnected()
fDistribution0.reseedRandomGenerator(JLong(2261))
double4 = fDistribution0.probability((-1499.442267480355), 1.1333588840402273E-182)
double5 = fDistribution0.density(4.169293918423203E144)
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test953', 'PASSING', result)

# Test 1109
# --- translated method: test1109 ---
double0 = 6.496772856703278E-221
fDistribution0 = FDistribution(6.496772856703278E-221, 6.496772856703278E-221)
double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double2 = fDistribution0.inverseCumulativeProbability(1.0E-6)
fDistribution0.reseedRandomGenerator(JLong(304))
int0 = 0
fDistribution0.reseedRandomGenerator(0)
boolean0 = fDistribution0.isSupportConnected()
fDistribution0.reseedRandomGenerator(JLong(304))
double4 = fDistribution0.probability(6.496772856703278E-221, 1144.18)
double5 = fDistribution0.density(1.9298305829106006E-293)
result = oracle_density(fDistribution0, (-840.6))
__record_result__('test1109', 'PASSING', result)

# Test 68
# --- translated method: test68 ---
fDistribution0 = FDistribution(1021.184966903218, 1021.184966903218, (-1499.442267480355))
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-2002.8))
double2 = fDistribution0.density(1333.85)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
boolean0 = fDistribution0.isSupportConnected()
fDistribution0.reseedRandomGenerator(JLong(2261))
double4 = fDistribution0.probability((-1499.442267480355), 1.1333588840402273E-182)
double5 = fDistribution0.density(4.169293918423203E144)
result = oracle_density(fDistribution0, 775.3095934)
__record_result__('test68', 'PASSING', result)

# Test 959
# --- translated method: test959 ---
fDistribution0 = FDistribution(374.9349, 3.9039430048314956)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(1866.3988)
double2 = fDistribution0.sample()
double3 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-4972)))
double4 = fDistribution0.density((-2.8245462428022094E-8))
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.cumulativeProbability(2.50909423828125)
double7 = fDistribution0.density(1870.4136524)
double8 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double9 = fDistribution0.density(2.50909423828125)
result = oracle_density(fDistribution0, 8.34188670055536E-10)
__record_result__('test959', 'PASSING', result)

# Test 642
# --- translated method: test642 ---
fDistribution0 = FDistribution(3.9039430048314956, 3.9039430048314956, 3.9039430048314956)
double0 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 1866.3988)
__record_result__('test642', 'PASSING', result)

# Test 44
# --- translated method: test44_dup1 ---
fDistribution0 = FDistribution(809.487137498, 809.487137498)
result = oracle_density(fDistribution0, 809.487137498)
__record_result__('test44', 'PASSING', result)

# Test 14
# --- translated method: test14 ---
well44497a0 = Well44497a(1437)
well44497a0.setSeed(1437)
fDistribution0 = FDistribution(well44497a0, 1437, 1437, 1437)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
result = oracle_density(fDistribution0, 1.0667524445105459E-7)
__record_result__('test14', 'PASSING', result)

# Test 6222
# --- translated method: test6222 ---
fDistribution0 = FDistribution(1.0, 378.123)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(2.0)
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double3 = fDistribution0.sample()
double4 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(2808))
double5 = fDistribution0.getSupportUpperBound()
double6 = fDistribution0.getSupportLowerBound()
result = oracle_density(fDistribution0, 0.10370804342979464)
__record_result__('test6222', 'PASSING', result)

# Test 3579
# --- translated method: test3579 ---
fDistribution0 = FDistribution(1328.008, 1328.008, 1328.008)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double0 = fDistribution0.sample()
fDistribution1 = FDistribution(1328.008, 1.0E-9, 1874.3531896757)
double1 = fDistribution1.density(1.0E-9)
result = oracle_density(fDistribution1, 0.3033223968319317)
__record_result__('test3579', 'PASSING', result)

# Test 576
# --- translated method: test576 ---
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
result = oracle_density(fDistribution0, 0.5)
__record_result__('test576', 'PASSING', result)

# Test 532
# --- translated method: test532 ---
double0 = 0.5
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
result = oracle_density(fDistribution0, 0.5)
__record_result__('test532', 'PASSING', result)

# Test 314
# --- translated method: test314 ---
double0 = 0.5
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
result = oracle_density(fDistribution0, 0.5)
__record_result__('test314', 'PASSING', result)

# Test 1329
# --- translated method: test1329 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.sample()
double5 = fDistribution0.probability(0.0030798934611478436, 1.0722227359663754)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test1329', 'PASSING', result)

# Test 20
# --- translated method: test20_dup2 ---
double0 = 3060.4
fDistribution0 = FDistribution(3060.4, 3060.4)
result = oracle_density(fDistribution0, 3060.4)
__record_result__('test20', 'PASSING', result)

# Test 1588
# --- translated method: test1588 ---
fDistribution0 = FDistribution(693.0, 693.0)
result = oracle_density(fDistribution0, 0.5936288833618164)
__record_result__('test1588', 'PASSING', result)

# Test 38
# --- translated method: test38_dup1 ---
double0 = 1687.3110391869857
fDistribution0 = FDistribution(1687.3110391869857, 1687.3110391869857)
double1 = 0.0
double2 = fDistribution0.sample()
double3 = fDistribution0.density(1687.3110391869857)
result = oracle_density(fDistribution0, 1687.3110391869857)
__record_result__('test38', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
well1024a0 = Well1024a(0)
intArray0 = JArray(JInt)(2)
intArray0[0] = (-1774)
intArray0[1] = 0
well1024a0.setSeed(intArray0)
fDistribution0 = FDistribution(well1024a0, 1.2829599363166098E-7, 1.2829599363166098E-7, 1.2829599363166098E-7)
result = oracle_density(fDistribution0, (-1774))
__record_result__('test6', 'PASSING', result)

# Test 1071
# --- translated method: test1071 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.cumulativeProbability((-1016.0787631002))
double2 = fDistribution0.density(3039.51618521)
result = oracle_density(fDistribution0, (-1.0))
__record_result__('test1071', 'PASSING', result)

# Test 1746
# --- translated method: test1746 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-1474.037864))
double2 = fDistribution0.cumulativeProbability(2.156647205352783)
fDistribution1 = FDistribution(1.0314914252462795, 1.0314914252462795, 323.31795990443385)
fDistribution2 = FDistribution(1.0314914252462795, 1.0241511229140965)
double3 = fDistribution2.getSupportUpperBound()
double4 = fDistribution2.getDenominatorDegreesOfFreedom()
double5 = fDistribution0.density((-2576.0885))
double6 = fDistribution0.cumulativeProbability(6.88615578404537E182)
result = oracle_density(fDistribution0, Double.NaN)
__record_result__('test1746', 'PASSING', result)

# Test 1839
# --- translated method: test1839 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = 2.016791373353671E-194
double2 = fDistribution0.density(978.9377295636143)
double3 = fDistribution0.getNumericalVariance()
well19937a0 = Well19937a(JObject(None, JArray(JInt)))
double4 = well19937a0.nextDouble()
fDistribution0.reseedRandomGenerator((JLong(-1)))
double5 = fDistribution0.cumulativeProbability(JDouble(JLong(3461)))
result = oracle_density(fDistribution0, 2.2043192390995983E-153)
__record_result__('test1839', 'PASSING', result)

# Test 1773
# --- translated method: test1773 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = 2.016791373353671E-194
double2 = fDistribution0.density(978.9377295636143)
double3 = fDistribution0.getNumericalVariance()
well19937a0 = Well19937a(JObject(None, JArray(JInt)))
double4 = well19937a0.nextDouble()
fDistribution0.reseedRandomGenerator((JLong(-1)))
double5 = fDistribution0.cumulativeProbability(JDouble(JLong(3461)))
result = oracle_density(fDistribution0, 2.2043192390995983E-153)
__record_result__('test1773', 'PASSING', result)

# Test 828
# --- translated method: test828 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-1474.037864))
double2 = fDistribution0.cumulativeProbability(2.156647205352783)
fDistribution1 = FDistribution(1.0314914252462795, 1.0314914252462795, 323.31795990443385)
fDistribution1.reseedRandomGenerator(JLong(0))
fDistribution2 = FDistribution(1.0314914252462795, 1.0241511229140965)
double3 = fDistribution2.getSupportUpperBound()
double4 = fDistribution2.getDenominatorDegreesOfFreedom()
double5 = fDistribution0.density((-2576.0885))
double6 = fDistribution0.cumulativeProbability(6.88615578404537E182)
result = oracle_density(fDistribution0, (-1.0))
__record_result__('test828', 'PASSING', result)

# Test 52
# --- translated method: test52_dup1 ---
fDistribution0 = FDistribution(0.5, 0.5)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.probability(0.5, 1.990680456161499)
double2 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY)
double3 = fDistribution0.probability((-846.330234), 3148.49314259488)
double4 = fDistribution0.density((-3280.618255118))
double5 = fDistribution0.density(0.5)
double6 = fDistribution0.density(0.5)
double7 = fDistribution0.density(0.18515679448477712)
double8 = fDistribution0.getNumericalVariance()
double9 = fDistribution0.density(0.5)
result = oracle_density(fDistribution0, 0.5)
__record_result__('test52', 'PASSING', result)

# Test 2268
# --- translated method: test2268 ---
fDistribution0 = FDistribution(1856.9, 1856.9)
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test2268', 'PASSING', result)

# Test 2234
# --- translated method: test2234 ---
fDistribution0 = FDistribution(1856.9, 1884.0601556987, 1856.9)
double0 = fDistribution0.density((-6.714376022102489E279))
double1 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
double2 = fDistribution0.cumulativeProbability(0.9026297667469598)
double3 = 2079.343288309564
fDistribution1 = FDistribution(1.0E-6, 2079.343288309564, 1.1421257156170637)
double4 = fDistribution1.getNumericalVariance()
double5 = fDistribution0.getNumericalMean()
result = oracle_density(fDistribution1, 2.20368595397207E-4)
__record_result__('test2234', 'PASSING', result)

# Test 436
# --- translated method: test436 ---
fDistribution0 = FDistribution(1.6033846134740535, 1.0)
double0 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 1.0)
__record_result__('test436', 'PASSING', result)

# Test 1060
# --- translated method: test1060 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.cumulativeProbability((-1.0))
double1 = fDistribution0.sample()
double2 = fDistribution0.density(0.0)
double3 = fDistribution0.density((-1136.021384709))
result = oracle_density(fDistribution0, 3.0220784595602374E-9)
__record_result__('test1060', 'PASSING', result)

# Test 1902
# --- translated method: test1902 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.cumulativeProbability((-1.0))
double1 = fDistribution0.sample()
double2 = fDistribution0.density(0.0)
double3 = fDistribution0.density((-1136.021384709))
double4 = fDistribution0.density(3.0220784595602374E-9)
double5 = fDistribution0.cumulativeProbability((-1136.021384709))
result = oracle_density(fDistribution0, 0.4999999702694424)
__record_result__('test1902', 'PASSING', result)

# Test 1765
# --- translated method: test1765 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1765', 'PASSING', result)

# Test 1736
# --- translated method: test1736 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
double0 = fDistribution0.getNumericalVariance()
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
result = oracle_density(fDistribution0, 0.005593237924614278)
__record_result__('test1736', 'PASSING', result)

# Test 1723
# --- translated method: test1723 ---
fDistribution0 = FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistribution0.density(6.39485115791896E288)
double1 = fDistribution0.cumulativeProbability((-833.4128637495246))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
double4 = fDistribution0.getSupportLowerBound()
double7 = fDistribution0.getNumericalMean()
double8 = fDistribution0.probability(0.9999999999998863, 3301.900812824166)
double9 = fDistribution0.density(1402.6)
result = oracle_density(fDistribution0, 1.740249660600677E-253)
__record_result__('test1723', 'PASSING', result)

# Test 1591
# --- translated method: test1591 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(3570.4)
result = oracle_density(fDistribution0, 1453.6197)
__record_result__('test1591', 'PASSING', result)

# Test 1563
# --- translated method: test1563 ---
fDistribution0 = FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistribution0.density(6.39485115791896E288)
double1 = fDistribution0.cumulativeProbability((-833.4128637495246))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
long0 = JLong(2992)
fDistribution0.reseedRandomGenerator(JLong(2992))
result = oracle_density(fDistribution0, Double.NaN)
__record_result__('test1563', 'PASSING', result)

# Test 1196
# --- translated method: test1196 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1196', 'PASSING', result)

# Test 1052
# --- translated method: test1052 ---
fDistribution0 = FDistribution(2.9850404523368767E-171, Double.POSITIVE_INFINITY, (-1.0))
double0 = fDistribution0.inverseCumulativeProbability(0.0)
double1 = fDistribution0.density(0.5110208988189697)
result = oracle_density(fDistribution0, Double.POSITIVE_INFINITY)
__record_result__('test1052', 'PASSING', result)

# Test 560
# --- translated method: test560 ---
fDistribution0 = FDistribution(1640.63403008, 1640.63403008)
double0 = fDistribution0.cumulativeProbability(1640.63403008)
double1 = fDistribution0.sample()
double2 = fDistribution0.density(1640.63403008)
double3 = fDistribution0.density((-1.0))
double4 = fDistribution0.getSupportUpperBound()
result = oracle_density(fDistribution0, Double.POSITIVE_INFINITY)
__record_result__('test560', 'PASSING', result)

# Test 26
# --- translated method: test26_dup1 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
double0 = fDistribution0.getNumericalVariance()
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
result = oracle_density(fDistribution0, 0.005593237924614278)
__record_result__('test26', 'PASSING', result)

# Test 6
# --- translated method: test6_dup1 ---
double0 = 2.9850404523368767E-171
fDistribution0 = FDistribution(2.9850404523368767E-171, Double.POSITIVE_INFINITY, (-1.0))
double1 = fDistribution0.inverseCumulativeProbability(0.0)
result = oracle_density(fDistribution0, 0.5110208988189697)
__record_result__('test6', 'PASSING', result)

# Test 4
# --- translated method: test4 ---
fDistribution0 = FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0)
result = oracle_density(fDistribution0, (-2897.921486753547))
__record_result__('test4', 'PASSING', result)

# Test 1649
# --- translated method: test1649 ---
well512a0 = Well512a(JObject(None, JArray(JInt)))
double0 = 2068.37626604447
fDistribution0 = FDistribution(2068.37626604447, 2068.37626604447, 2068.37626604447)
result = oracle_density(fDistribution0, 1.0E-6)
__record_result__('test1649', 'PASSING', result)

# Test 1411
# --- translated method: test1411 ---
double0 = 935.8
fDistribution0 = FDistribution(935.8, 935.8, 935.8)
double1 = fDistribution0.cumulativeProbability(563.509329)
fDistribution0.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.inverseCumulativeProbability(JLong(0))
double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
fDistribution0.reseedRandomGenerator(JLong(0))
double4 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.getSupportLowerBound()
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1411', 'PASSING', result)

# Test 1397
# --- translated method: test1397 ---
well512a0 = Well512a(JObject(None, JArray(JInt)))
fDistribution0 = FDistribution(2068.37626604447, 2068.37626604447, 2068.37626604447)
float0 = well512a0.nextFloat()
double0 = fDistribution0.density(1.0282887249564534)
double1 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 459.8855013256596)
__record_result__('test1397', 'PASSING', result)

# Test 1617
# --- translated method: test1617 ---
fDistribution0 = FDistribution(2404.9886806, 358.4286978084, 2404.9886806)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(2.0)
result = oracle_density(fDistribution0, 4.813415383883386E-14)
__record_result__('test1617', 'PASSING', result)

# Test 98
# --- translated method: test98 ---
double0 = 358.4286978084
fDistribution0 = FDistribution(2404.9886806, 358.4286978084, 2404.9886806)
double1 = fDistribution0.sample()
double2 = fDistribution0.density(2.0)
result = oracle_density(fDistribution0, 4.813415383883386E-14)
__record_result__('test98', 'PASSING', result)

# Test 90
# --- translated method: test90 ---
fDistribution0 = FDistribution(935.8, 935.8, 935.8)
double0 = 762.3323797
long0 = JLong(0)
double1 = fDistribution0.cumulativeProbability(563.509329)
fDistribution0.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.inverseCumulativeProbability(JLong(0))
double3 = fDistribution0.density(563.509329)
result = oracle_density(fDistribution0, 762.3323797)
__record_result__('test90', 'PASSING', result)

# Test 46
# --- translated method: test46 ---
mersenneTwister0 = MersenneTwister(JLong(960))
byteArray0 = JArray(JByte)(0)
mersenneTwister0.nextBytes(byteArray0)
double0 = mersenneTwister0.nextGaussian()
fDistribution0 = FDistribution(mersenneTwister0, JLong(960), 4278.3664818, 4278.3664818)
double1 = fDistribution0.density(4278.3664818)
double2 = fDistribution0.density(688.950505994)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.getSupportUpperBound()
int0 = mersenneTwister0.nextInt()
double5 = fDistribution0.density((-5528.81))
intArray0 = JArray(JInt)(1)
intArray0[0] = (-1568998544)
mersenneTwister0.setSeed(intArray0)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double6 = fDistribution0.getNumericalVariance()
double7 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, (-1446.74746176))
__record_result__('test46', 'PASSING', result)

# Test 34
# --- translated method: test34 ---
fDistribution0 = FDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 2.4485788345336914, 2.4485788345336914, 2.4485788345336914)
double0 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, (-3073.0))
__record_result__('test34', 'PASSING', result)

# Test 1329
# --- translated method: test1329_dup1 ---
fDistribution0 = FDistribution(1.0E-9, 2051.32091374929)
double0 = fDistribution0.getNumericalVariance()
well1024a0 = Well1024a()
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1329', 'PASSING', result)

# Test 1020
# --- translated method: test1020 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1020', 'PASSING', result)

# Test 1081
# --- translated method: test1081 ---
fDistribution0 = FDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 1.549533655901835E-8, 1.549533655901835E-8, 1.549533655901835E-8)
well1024a0 = Well1024a(JLong(2147483648))
int0 = well1024a0.nextInt()
double1 = fDistribution0.density(6.390098458668406E-8)
double2 = fDistribution0.cumulativeProbability(1.549533655901835E-8)
result = oracle_density(fDistribution0, 1.549533655901835E-8)
__record_result__('test1081', 'PASSING', result)

# Test 1082
# --- translated method: test1082 ---
fDistribution0 = FDistribution(3251.52342803, 3251.52342803, 3251.52342803)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-527)))
double1 = fDistribution0.getSupportUpperBound()
double2 = fDistribution0.density(3251.52342803)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.density(Double.POSITIVE_INFINITY)
fDistribution0.reseedRandomGenerator((JLong(-128)))
double5 = fDistribution0.density(2475.006211607)
result = oracle_density(fDistribution0, 609.69)
__record_result__('test1082', 'PASSING', result)

# Test 20
# --- translated method: test20_dup3 ---
fDistribution0 = FDistribution(3251.52342803, 3251.52342803, 3251.52342803)
long0 = JLong(0)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-527)))
double1 = fDistribution0.getSupportUpperBound()
double2 = fDistribution0.density(3251.52342803)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.density(Double.POSITIVE_INFINITY)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double5 = fDistribution0.density(2475.006211607)
result = oracle_density(fDistribution0, 609.69)
__record_result__('test20', 'PASSING', result)

# Test 1461
# --- translated method: test1461 ---
fDistribution0 = FDistribution(9.733296875162318E15, 9.733296875162318E15, 4845.257104389439)
result = oracle_density(fDistribution0, 2.585424923859297E-4)
__record_result__('test1461', 'PASSING', result)

# Test 750
# --- translated method: test750 ---
double0 = 3263.064840482087
fDistribution0 = FDistribution(3263.064840482087, 2615.55131217)
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.density(1.0E-9)
double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double4 = fDistribution0.cumulativeProbability(3263.064840482087)
double5 = fDistribution0.density(0.0)
double6 = fDistribution0.inverseCumulativeProbability(0.0)
double7 = fDistribution0.density(379.941529644704)
double8 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 3.610333312791256E161)
__record_result__('test750', 'PASSING', result)

# Test 1490
# --- translated method: test1490 ---
double0 = 0.0
fDistribution0 = FDistribution(1.0E-9, 9.822874513787383E-9)
result = oracle_density(fDistribution0, 9.822874513787383E-9)
__record_result__('test1490', 'PASSING', result)

# Test 1333
# --- translated method: test1333 ---
fDistribution0 = FDistribution(1.6158905774120608E-5, 1.6158905774120608E-5, 1.6158905774120608E-5)
double0 = fDistribution0.cumulativeProbability(0.5)
double1 = fDistribution0.inverseCumulativeProbability(1.6158905774120608E-5)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
result = oracle_density(fDistribution0, 9.733296871863052E15)
__record_result__('test1333', 'PASSING', result)

# Test 1253
# --- translated method: test1253 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
result = oracle_density(fDistribution0, 5.515817703577808E-8)
__record_result__('test1253', 'PASSING', result)

# Test 1025
# --- translated method: test1025 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
result = oracle_density(fDistribution0, 5.515817703577808E-8)
__record_result__('test1025', 'PASSING', result)

# Test 30
# --- translated method: test30 ---
fDistribution0 = FDistribution(1239.614134, 1.0, 2674.3458673988)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-1580)))
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test30', 'PASSING', result)

# Test 24
# --- translated method: test24 ---
double0 = 3263.0471
fDistribution0 = FDistribution(3263.0471, 4845.257104389439)
double1 = fDistribution0.sample()
double2 = 835.97204077
result = oracle_density(fDistribution0, 835.97204077)
__record_result__('test24', 'PASSING', result)

# Test 2
# --- translated method: test2 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
result = oracle_density(fDistribution0, (-1605.0511047))
__record_result__('test2', 'PASSING', result)

# Test 72
# --- translated method: test72 ---
jDKRandomGenerator0 = JDKRandomGenerator()
longStream0 = jDKRandomGenerator0.longs()
doubleStream0 = jDKRandomGenerator0.doubles()
double0 = 1370.42046544
double1 = (-162.7536781361)
fDistribution0 = FDistribution(jDKRandomGenerator0, 1370.42046544, 5.402252865260326E-227, (-162.7536781361))
result = oracle_density(fDistribution0, 1370.42046544)
__record_result__('test72', 'PASSING', result)

# Test 470
# --- translated method: test470 ---
fDistribution0 = FDistribution(1257.6172163848, 3165.489)
result = oracle_density(fDistribution0, 1257.6172163848)
__record_result__('test470', 'PASSING', result)

# Test 1939
# --- translated method: test1939 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double1 = fDistribution0.density(1.0867813691808503)
fDistribution0.reseedRandomGenerator((-1))
double2 = Double.POSITIVE_INFINITY
result = oracle_density(fDistribution0, Double.POSITIVE_INFINITY)
__record_result__('test1939', 'PASSING', result)

# Test 1823
# --- translated method: test1823 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.density(1.0867813691808503)
double2 = fDistribution0.cumulativeProbability(4.0)
long0 = JLong(0)
long1 = JLong(58)
fDistribution0.reseedRandomGenerator(JLong(58))
fDistribution1 = FDistribution(3587.71606, 1.0867813691808503, 0.5)
boolean1 = fDistribution1.isSupportConnected()
double3 = fDistribution0.density((-3.691100820545433E-8))
result = oracle_density(fDistribution1, 4.0)
__record_result__('test1823', 'PASSING', result)

# Test 863
# --- translated method: test863 ---
fDistribution0 = FDistribution(0.589846134185791, 5.82391923137467E-8, 0.0)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.density(9.10188065809885E8)
double3 = fDistribution0.density(9.10188065809885E8)
boolean0 = fDistribution0.isSupportConnected()
double4 = fDistribution0.cumulativeProbability(9.101880658098861E8)
boolean1 = fDistribution0.isSupportConnected()
double5 = fDistribution0.getNumericalMean()
double6 = fDistribution0.cumulativeProbability(Double.NaN)
double7 = fDistribution0.density(9.101880658098861E8)
double8 = fDistribution0.density(506.0335936)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test863', 'PASSING', result)

# Test 1208
# --- translated method: test1208 ---
double0 = 0.589846134185791
fDistribution0 = FDistribution(0.589846134185791, 5.82391923137467E-8, 0.0)
double1 = fDistribution0.sample()
double2 = fDistribution0.sample()
double3 = fDistribution0.density(9.10188065809885E8)
double4 = fDistribution0.density(9.10188065809885E8)
boolean0 = fDistribution0.isSupportConnected()
double5 = fDistribution0.cumulativeProbability(9.101880658098861E8)
boolean1 = fDistribution0.isSupportConnected()
double6 = fDistribution0.getNumericalMean()
double7 = fDistribution0.cumulativeProbability(Double.NaN)
double8 = fDistribution0.density(9.101880658098861E8)
double9 = fDistribution0.density(506.0335936)
result = oracle_density(fDistribution0, 1.0)
__record_result__('test1208', 'PASSING', result)

# Test 218
# --- translated method: test218 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.density(1.0867813691808503)
fDistribution0.reseedRandomGenerator((-1))
result = oracle_density(fDistribution0, Double.POSITIVE_INFINITY)
__record_result__('test218', 'PASSING', result)

# Test 68
# --- translated method: test68_dup1 ---
fDistribution0 = FDistribution(0.589846134185791, 5.82391923137467E-8, 0.0)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.density(9.10188065809885E8)
double3 = fDistribution0.density(9.10188065809885E8)
boolean0 = fDistribution0.isSupportConnected()
boolean1 = fDistribution0.isSupportConnected()
double4 = fDistribution0.getNumericalMean()
double5 = fDistribution0.cumulativeProbability(Double.NaN)
double6 = fDistribution0.density(506.0335936)
result = oracle_density(fDistribution0, (-14.59031374564242))
__record_result__('test68', 'PASSING', result)

# Test 578
# --- translated method: test578 ---
fDistribution0 = FDistribution(1227.5459395, 1227.5459395, 1227.5459395)
double0 = fDistribution0.cumulativeProbability(1227.5459395)
double1 = fDistribution0.density(4197.18529894657)
fDistribution0.reseedRandomGenerator(JLong(2047))
result = oracle_density(fDistribution0, JLong(2047))
__record_result__('test578', 'PASSING', result)

# Test 592
# --- translated method: test592 ---
fDistribution0 = FDistribution(2.0, 0.9883712800844144)
double0 = fDistribution0.getNumericalVariance()
result = oracle_density(fDistribution0, 0.9883712800844144)
__record_result__('test592', 'PASSING', result)

# Test 1591
# --- translated method: test1591_dup1 ---
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test1591', 'PASSING', result)

# Test 1751
# --- translated method: test1751 ---
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
double0 = fDistribution0.density(1.0E-9)
mersenneTwister0 = MersenneTwister()
mersenneTwister0.setSeed(JLong(2518))
double1 = 4.278478878300888E134
result = oracle_density(fDistribution0, 365.0)
__record_result__('test1751', 'PASSING', result)

# Test 214
# --- translated method: test214 ---
double0 = 1153.023584632
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
result = oracle_density(fDistribution0, 1.0E-9)
__record_result__('test214', 'PASSING', result)

# Test 32
# --- translated method: test32_dup1 ---
double0 = 799.6766161976
fDistribution0 = FDistribution(799.6766161976, 799.6766161976, 799.6766161976)
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
double3 = Double.NaN
fDistribution0.reseedRandomGenerator((JLong(-677)))
double4 = fDistribution0.probability((-1718.74346404373), Double.NaN)
result = oracle_density(fDistribution0, (-563.1120565127078))
__record_result__('test32', 'PASSING', result)
