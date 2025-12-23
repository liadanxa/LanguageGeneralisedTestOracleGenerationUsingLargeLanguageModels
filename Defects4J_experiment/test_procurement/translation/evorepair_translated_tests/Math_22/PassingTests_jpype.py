# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_22\PassingTests.java

from java.io import File
from java.lang import Boolean
from java.lang import Byte
from java.lang import Character
from java.lang import Comparable
from java.lang import Double
from java.lang import Float
from java.lang import Integer
from java.lang import Long
from java.lang import Math
from java.lang import Number
from java.lang import Object
from java.lang import Short
from java.lang import String
from java.lang import System
from java.net import URL
from java.text import DateFormat
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.stream import DoubleStream
from java.util.stream import LongStream
from org.apache.commons.math3.distribution import AbstractRealDistribution
from org.apache.commons.math3.distribution import FDistribution
from org.apache.commons.math3.random import ISAACRandom
from org.apache.commons.math3.random import JDKRandomGenerator
from org.apache.commons.math3.random import MersenneTwister
from org.apache.commons.math3.random import RandomGenerator
from org.apache.commons.math3.random import Well1024a
from org.apache.commons.math3.random import Well19937a
from org.apache.commons.math3.random import Well19937c
from org.apache.commons.math3.random import Well44497a
from org.apache.commons.math3.random import Well44497b
from org.apache.commons.math3.random import Well512a
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Second
from org.jfree.data.time import SerialDate
from org.jfree.data.time import SimpleTimePeriod
from org.jfree.data.time import SpreadsheetDate
from org.jfree.data.time import TimeSeries
from org.jfree.data.time import TimeSeriesDataItem
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.data.xy import CategoryTableXYDataset
from org.jfree.data.xy import DefaultTableXYDataset
from org.jfree.data.xy import DefaultXYDataset
from org.jfree.data.xy import OHLCDataItem
from org.jfree.data.xy import XYDataItem
from org.jfree.data.xy import XYDatasetTableModel
from org.jfree.data.xy import XYSeries
from org.junit import After
from org.junit import Before
from org.junit import Test
from org.junit.runner import RunWith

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

# Test 3226
# --- translated method: test3226 ---
double0 = 0.613389253616333
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double1 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double2 = fDistribution0.density_original((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density_original(1976.783199888482)
double9 = fDistribution0.getSolverAbsoluteAccuracy()
double10 = fDistribution0.density(1.0)

# Test 3005
# --- translated method: test3005 ---
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double0 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double1 = (-0.601803788604329)
double2 = fDistribution0.density_original((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density_original(1976.783199888482)
double9 = fDistribution0.getSolverAbsoluteAccuracy()
double10 = fDistribution0.density(1.0)

# Test 2789
# --- translated method: test2789 ---
fDistribution0 = FDistribution(0.613389253616333, 1.3041809768060802E52, 700.5348875296553)
double0 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(547))
double1 = (-0.601803788604329)
double2 = fDistribution0.density_original((-0.601803788604329))
double3 = fDistribution0.density(700.5348875296553)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(700.5348875296553)
fDistribution0.reseedRandomGenerator(JLong(1335))
double6 = fDistribution0.cumulativeProbability((-2.0240091))
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.density_original(1976.783199888482)
double9 = fDistribution0.getSolverAbsoluteAccuracy()
double10 = fDistribution0.density(1.0)

# Test 3032
# --- translated method: test3032 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = fDistribution1.density_original(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution1.density(5.313260500894078E-10)

# Test 2736
# --- translated method: test2736 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = 941.0319802659808
double1 = fDistribution1.density_original(941.0319802659808)
long0 = JLong(0)
fDistribution1.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution1.density(5.313260500894078E-10)

# Test 2327
# --- translated method: test2327 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double0 = fDistribution1.density_original(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution1.density(5.313260500894078E-10)

# Test 1484
# --- translated method: test1484 ---
fDistribution0 = FDistribution(1498.9857320806368, 1498.9857320806368, 1498.9857320806368)
fDistribution1 = FDistribution(3446.7498492, 1.0E-6, (-1.0))
double0 = fDistribution1.cumulativeProbability((-1.0))
fDistribution1.reseedRandomGenerator(JLong(547))
double1 = fDistribution1.density_original(941.0319802659808)
fDistribution1.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution1.density(5.313260500894078E-10)

# Test 44
# --- translated method: test44 ---
fDistribution0 = FDistribution(1.987228872666507E-7, 1.987228872666507E-7, (-1924.36))
double0 = fDistribution0.density((-1183.018))
double1 = fDistribution0.density((-1924.36))
double2 = fDistribution0.calculateNumericalVariance()
double3 = fDistribution0.density(Double.POSITIVE_INFINITY)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(Double.NaN)
double6 = fDistribution0.density(2760.4)

# Test 40
# --- translated method: test40 ---
double0 = 502.89
double1 = 0.0
fDistribution0 = FDistribution(502.89, 502.89, 0.0)
double2 = fDistribution0.density(502.89)
double3 = fDistribution0.density_original(34.583202068008)
fDistribution0.reseedRandomGenerator(JLong(4577762542105553359))
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.density((-578.61755))

# Test 26
# --- translated method: test26 ---
double0 = 2469.9
fDistribution0 = FDistribution(2469.9, 2469.9)
double1 = fDistribution0.density(2469.9)

# Test 1131
# --- translated method: test1131 ---
double0 = 98.31818692565744
double1 = 1.4403494631058154E207
fDistribution0 = FDistribution(98.31818692565744, 1.4403494631058154E207)
double2 = fDistribution0.density_original(98.31818692565744)
double3 = fDistribution0.density((-1493.13865))
double4 = fDistribution0.getSupportLowerBound()
double5 = fDistribution0.density_original(1.4403494631058154E207)
double6 = fDistribution0.density(1.0)

# Test 957
# --- translated method: test957 ---
fDistribution0 = FDistribution(98.31818692565744, 1.4403494631058154E207)
double0 = fDistribution0.density_original(98.31818692565744)
double1 = fDistribution0.density((-1493.13865))
double2 = fDistribution0.getSupportLowerBound()
double3 = fDistribution0.density_original(1.4403494631058154E207)
double4 = fDistribution0.density(1.0)

# Test 1097
# --- translated method: test1097 ---
fDistribution0 = FDistribution(104.085589010206, 104.085589010206)
fDistribution1 = FDistribution(1.0, Double.NaN)
double0 = fDistribution1.density(1.0)

# Test 272
# --- translated method: test272 ---
fDistribution0 = FDistribution(612.0250984, 612.0250984, 612.0250984)
double0 = fDistribution0.density((JLong(-1)))

# Test 3331
# --- translated method: test3331 ---
fDistribution0 = FDistribution(1.7636451721191406, 1.7636451721191406, 0.8623241480833466)
double0 = fDistribution0.density_original(0.8623241480833466)
double1 = fDistribution0.density(Double.POSITIVE_INFINITY)
double2 = fDistribution0.density(0.26687708975190133)
double3 = fDistribution0.getNumericalMean()
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.calculateNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(0))
double6 = fDistribution0.density(6.348495814543874E-92)

# Test 1809
# --- translated method: test1809 ---
fDistribution0 = FDistribution(38.968935669894655, 499.0, 1.5)
fDistribution0.reseedRandomGenerator((JLong(-1182)))
fDistribution1 = FDistribution(499.0, 1.2604075080033292E50)
double0 = fDistribution1.density_original(9.157415190772628)
double1 = fDistribution1.density_original(499.0)
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double3 = fDistribution1.density(9.157415190772628)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution1.density(1.0)

# Test 832
# --- translated method: test832 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
double0 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator((JLong(-1884)))
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.density(1.3561940859485342E-9)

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
double5 = fDistribution0.density(Double.NaN)

# Test 679
# --- translated method: test679 ---
fDistribution0 = FDistribution(91.13844957, 91.13844957, 91.13844957)
long0 = JLong(2935890503282001226)
double0 = fDistribution0.density(1.2493696959436675E-93)

# Test 782
# --- translated method: test782 ---
well19937c0 = Well19937c(JLong(0))
fDistribution0 = FDistribution(well19937c0, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, JLong(0))
double0 = fDistribution0.density(1329.338558290606)

# Test 836
# --- translated method: test836 ---
fDistribution0 = FDistribution(0.5, 4340.4575860296, 4340.4575860296)
double0 = fDistribution0.density(0.5)

# Test 724
# --- translated method: test724 ---
fDistribution0 = FDistribution(3.466887271843006E138, 3.466887271843006E138, 3.466887271843006E138)
double0 = fDistribution0.density_original(3.466887271843006E138)
fDistribution0.reseedRandomGenerator((JLong(-800)))
double1 = fDistribution0.getDenominatorDegreesOfFreedom()
double2 = fDistribution0.getSupportUpperBound()
iSAACRandom0 = ISAACRandom((JLong(-800)))
double3 = 1850.0
fDistribution1 = FDistribution(iSAACRandom0, 1.0E-6, 3.466887271843006E138, 1850.0)
double4 = fDistribution0.density_original(Double.POSITIVE_INFINITY)
double5 = fDistribution1.density(Double.NaN)

# Test 1754
# --- translated method: test1754 ---
double0 = 321.3213
fDistribution0 = FDistribution(321.3213, 1373.2369)
double1 = fDistribution0.density((-1.0))
double2 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double3 = fDistribution0.density(1.0E-6)

# Test 1977
# --- translated method: test1977 ---
double0 = 1460.2938319
double1 = Double.POSITIVE_INFINITY
fDistribution0 = FDistribution(1460.2938319, 1460.2938319, Double.POSITIVE_INFINITY)
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)

# Test 114
# --- translated method: test114 ---
double0 = 321.3213
fDistribution0 = FDistribution(321.3213, 1373.2369)
double1 = fDistribution0.density((-1.0))
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.density(0.007716519237479304)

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
double6 = fDistribution0.density(1.0E-9)

# Test 1109
# --- translated method: test1109 ---
double0 = 6.496772856703278E-221
fDistribution0 = FDistribution(6.496772856703278E-221, 6.496772856703278E-221)
double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double2 = fDistribution0.inverseCumulativeProbability(1.0E-6)
double3 = fDistribution0.getSolverAbsoluteAccuracy()
fDistribution0.reseedRandomGenerator(JLong(304))
int0 = 0
fDistribution0.reseedRandomGenerator(0)
boolean0 = fDistribution0.isSupportConnected()
fDistribution0.reseedRandomGenerator(JLong(304))
double4 = fDistribution0.probability(6.496772856703278E-221, 1144.18)
double5 = fDistribution0.density(1.9298305829106006E-293)
double6 = fDistribution0.density((-840.6))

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
double6 = fDistribution0.density(775.3095934)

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
double9 = fDistribution0.density_original(2.50909423828125)
double10 = fDistribution0.density(8.34188670055536E-10)

# Test 642
# --- translated method: test642 ---
fDistribution0 = FDistribution(3.9039430048314956, 3.9039430048314956, 3.9039430048314956)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(1866.3988)

# Test 44
# --- translated method: test44_dup1 ---
fDistribution0 = FDistribution(809.487137498, 809.487137498)
double0 = fDistribution0.density(809.487137498)

# Test 14
# --- translated method: test14 ---
well44497a0 = Well44497a(1437)
well44497a0.setSeed(1437)
fDistribution0 = FDistribution(well44497a0, 1437, 1437, 1437)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
double3 = fDistribution0.density(1.0667524445105459E-7)

# Test 6222
# --- translated method: test6222 ---
fDistribution0 = FDistribution(1.0, 378.123)
double0 = fDistribution0.sample()
double1 = fDistribution0.density_original(2.0)
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double3 = fDistribution0.sample()
double4 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(2808))
double5 = fDistribution0.getSupportUpperBound()
double6 = fDistribution0.getSupportLowerBound()
double7 = fDistribution0.density(0.10370804342979464)

# Test 3579
# --- translated method: test3579 ---
fDistribution0 = FDistribution(1328.008, 1328.008, 1328.008)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double0 = fDistribution0.sample()
fDistribution1 = FDistribution(1328.008, 1.0E-9, 1874.3531896757)
double1 = fDistribution1.density(1.0E-9)
double2 = fDistribution1.density(0.3033223968319317)

# Test 576
# --- translated method: test576 ---
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
double0 = fDistribution0.density(0.5)

# Test 532
# --- translated method: test532 ---
double0 = 0.5
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
double1 = fDistribution0.density(0.5)

# Test 314
# --- translated method: test314 ---
double0 = 0.5
fDistribution0 = FDistribution(0.5, 0.5, 0.5)
double1 = fDistribution0.density(0.5)

# Test 1329
# --- translated method: test1329 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.sample()
double5 = fDistribution0.probability(0.0030798934611478436, 1.0722227359663754)
double6 = fDistribution0.density(1.0)

# Test 20
# --- translated method: test20_dup2 ---
double0 = 3060.4
fDistribution0 = FDistribution(3060.4, 3060.4)
double1 = fDistribution0.density(3060.4)

# Test 1588
# --- translated method: test1588 ---
fDistribution0 = FDistribution(693.0, 693.0)
double0 = fDistribution0.density(0.5936288833618164)

# Test 38
# --- translated method: test38_dup1 ---
double0 = 1687.3110391869857
fDistribution0 = FDistribution(1687.3110391869857, 1687.3110391869857)
double1 = 0.0
double2 = fDistribution0.sample()
double3 = fDistribution0.density_original(1687.3110391869857)
double4 = fDistribution0.density(1687.3110391869857)

# Test 6
# --- translated method: test6 ---
well1024a0 = Well1024a(0)
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = (-1774)
intArray0[1] = 0
well1024a0.setSeed(intArray0)
fDistribution0 = FDistribution(well1024a0, 1.2829599363166098E-7, 1.2829599363166098E-7, 1.2829599363166098E-7)
double0 = fDistribution0.density((-1774))

# Test 1071
# --- translated method: test1071 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.cumulativeProbability((-1016.0787631002))
double2 = fDistribution0.density_original(3039.51618521)
double3 = fDistribution0.density((-1.0))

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
double7 = fDistribution0.density(Double.NaN)

# Test 1839
# --- translated method: test1839 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = 2.016791373353671E-194
double2 = fDistribution0.density(978.9377295636143)
double3 = fDistribution0.getNumericalVariance()
well19937a0 = Well19937a((int[]) None)
double4 = well19937a0.nextDouble()
fDistribution0.reseedRandomGenerator((JLong(-1)))
double5 = fDistribution0.cumulativeProbability(JDouble(JLong(3461)))
double6 = fDistribution0.density(2.2043192390995983E-153)

# Test 1773
# --- translated method: test1773 ---
fDistribution0 = FDistribution(1.0314914252462795, 978.9377295636143)
double0 = fDistribution0.getNumericalVariance()
double1 = 2.016791373353671E-194
double2 = fDistribution0.density(978.9377295636143)
double3 = fDistribution0.getNumericalVariance()
well19937a0 = Well19937a((int[]) None)
double4 = well19937a0.nextDouble()
fDistribution0.reseedRandomGenerator((JLong(-1)))
double5 = fDistribution0.cumulativeProbability(JDouble(JLong(3461)))
double6 = fDistribution0.density(2.2043192390995983E-153)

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
double7 = fDistribution0.density((-1.0))

# Test 52
# --- translated method: test52_dup1 ---
fDistribution0 = FDistribution(0.5, 0.5)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.probability(0.5, 1.990680456161499)
double2 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY)
double3 = fDistribution0.probability((-846.330234), 3148.49314259488)
double4 = fDistribution0.density_original((-3280.618255118))
double5 = fDistribution0.density_original(0.5)
double6 = fDistribution0.density_original(0.5)
double7 = fDistribution0.density_original(0.18515679448477712)
double8 = fDistribution0.calculateNumericalVariance()
double9 = fDistribution0.density(0.5)
double10 = fDistribution0.density(0.5)

# Test 2268
# --- translated method: test2268 ---
fDistribution0 = FDistribution(1856.9, 1856.9)
double0 = fDistribution0.density(1.0E-9)

# Test 2234
# --- translated method: test2234 ---
fDistribution0 = FDistribution(1856.9, 1884.0601556987, 1856.9)
double0 = fDistribution0.density((-6.714376022102489E279))
double1 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
double2 = fDistribution0.cumulativeProbability(0.9026297667469598)
double3 = 2079.343288309564
fDistribution1 = FDistribution(1.0E-6, 2079.343288309564, 1.1421257156170637)
double4 = fDistribution1.calculateNumericalVariance()
double5 = fDistribution0.getNumericalMean()
double6 = fDistribution1.density(2.20368595397207E-4)

# Test 436
# --- translated method: test436 ---
fDistribution0 = FDistribution(1.6033846134740535, 1.0)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(1.0)

# Test 1060
# --- translated method: test1060 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.cumulativeProbability((-1.0))
double1 = fDistribution0.sample()
double2 = fDistribution0.density_original(0.0)
double3 = fDistribution0.density_original((-1136.021384709))
double4 = fDistribution0.density(3.0220784595602374E-9)

# Test 1902
# --- translated method: test1902 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.cumulativeProbability((-1.0))
double1 = fDistribution0.sample()
double2 = fDistribution0.density_original(0.0)
double3 = fDistribution0.density_original((-1136.021384709))
double4 = fDistribution0.density(3.0220784595602374E-9)
double5 = fDistribution0.cumulativeProbability((-1136.021384709))
double6 = fDistribution0.density(0.4999999702694424)

# Test 1765
# --- translated method: test1765 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double0 = fDistribution0.density(1.0E-9)

# Test 1736
# --- translated method: test1736 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
double0 = fDistribution0.getNumericalVariance()
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double1 = fDistribution0.density(0.005593237924614278)

# Test 1723
# --- translated method: test1723 ---
fDistribution0 = FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistribution0.density_original(6.39485115791896E288)
double1 = fDistribution0.cumulativeProbability((-833.4128637495246))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
double4 = fDistribution0.getSupportLowerBound()
double5 = fDistribution0.getSolverAbsoluteAccuracy()
double6 = fDistribution0.getSolverAbsoluteAccuracy()
double7 = fDistribution0.getNumericalMean()
double8 = fDistribution0.probability(0.9999999999998863, 3301.900812824166)
double9 = fDistribution0.density_original(1402.6)
double10 = fDistribution0.density(1.740249660600677E-253)

# Test 1591
# --- translated method: test1591 ---
fDistribution0 = FDistribution(3.0220784595602374E-9, 3570.4)
double0 = fDistribution0.sample()
double1 = fDistribution0.density_original(3570.4)
double2 = fDistribution0.density(1453.6197)

# Test 1563
# --- translated method: test1563 ---
fDistribution0 = FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistribution0.density_original(6.39485115791896E288)
double1 = fDistribution0.cumulativeProbability((-833.4128637495246))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
long0 = JLong(2992)
fDistribution0.reseedRandomGenerator(JLong(2992))
double4 = fDistribution0.density(Double.NaN)

# Test 1196
# --- translated method: test1196 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double0 = fDistribution0.density(1.0E-9)

# Test 1052
# --- translated method: test1052 ---
fDistribution0 = FDistribution(2.9850404523368767E-171, Double.POSITIVE_INFINITY, (-1.0))
double0 = fDistribution0.inverseCumulativeProbability(0.0)
double1 = fDistribution0.density(0.5110208988189697)
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)

# Test 560
# --- translated method: test560 ---
fDistribution0 = FDistribution(1640.63403008, 1640.63403008)
double0 = fDistribution0.cumulativeProbability(1640.63403008)
double1 = fDistribution0.sample()
double2 = fDistribution0.density_original(1640.63403008)
double3 = fDistribution0.density((-1.0))
double4 = fDistribution0.getSupportUpperBound()
double5 = fDistribution0.density(Double.POSITIVE_INFINITY)

# Test 26
# --- translated method: test26_dup1 ---
fDistribution0 = FDistribution(442.852919, 1890.0)
double0 = fDistribution0.getNumericalVariance()
long0 = JLong(9154082963658192752)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double1 = fDistribution0.density(0.005593237924614278)

# Test 6
# --- translated method: test6_dup1 ---
double0 = 2.9850404523368767E-171
fDistribution0 = FDistribution(2.9850404523368767E-171, Double.POSITIVE_INFINITY, (-1.0))
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.density(0.5110208988189697)

# Test 4
# --- translated method: test4 ---
fDistribution0 = FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0)
double0 = fDistribution0.density((-2897.921486753547))

# Test 1649
# --- translated method: test1649 ---
well512a0 = Well512a((int[]) None)
double0 = 2068.37626604447
fDistribution0 = FDistribution(2068.37626604447, 2068.37626604447, 2068.37626604447)
double1 = fDistribution0.density(1.0E-6)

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
double7 = fDistribution0.density(1.0E-9)

# Test 1397
# --- translated method: test1397 ---
well512a0 = Well512a((int[]) None)
fDistribution0 = FDistribution(2068.37626604447, 2068.37626604447, 2068.37626604447)
float0 = well512a0.nextFloat()
double0 = fDistribution0.density(1.0282887249564534)
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.density(459.8855013256596)

# Test 1617
# --- translated method: test1617 ---
fDistribution0 = FDistribution(2404.9886806, 358.4286978084, 2404.9886806)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(2.0)
double2 = fDistribution0.density(4.813415383883386E-14)

# Test 98
# --- translated method: test98 ---
double0 = 358.4286978084
fDistribution0 = FDistribution(2404.9886806, 358.4286978084, 2404.9886806)
double1 = fDistribution0.sample()
double2 = fDistribution0.density(2.0)
double3 = fDistribution0.density(4.813415383883386E-14)

# Test 90
# --- translated method: test90 ---
fDistribution0 = FDistribution(935.8, 935.8, 935.8)
double0 = 762.3323797
long0 = JLong(0)
double1 = fDistribution0.cumulativeProbability(563.509329)
fDistribution0.reseedRandomGenerator(JLong(0))
double2 = fDistribution0.inverseCumulativeProbability(JLong(0))
double3 = fDistribution0.density_original(563.509329)
double4 = fDistribution0.density(762.3323797)

# Test 46
# --- translated method: test46 ---
mersenneTwister0 = MersenneTwister(JLong(960))
byteArray0 = JArrayJObject((0), JClass("JByte"))
mersenneTwister0.nextBytes(byteArray0)
double0 = mersenneTwister0.nextGaussian()
fDistribution0 = FDistribution(mersenneTwister0, JLong(960), 4278.3664818, 4278.3664818)
double1 = fDistribution0.density(4278.3664818)
double2 = fDistribution0.density_original(688.950505994)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.getSupportUpperBound()
int0 = mersenneTwister0.nextInt()
double5 = fDistribution0.density_original((-5528.81))
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = (-1568998544)
mersenneTwister0.setSeed(intArray0)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double6 = fDistribution0.getNumericalVariance()
double7 = fDistribution0.calculateNumericalVariance()
double8 = fDistribution0.density((-1446.74746176))

# Test 34
# --- translated method: test34 ---
fDistribution0 = FDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 2.4485788345336914, 2.4485788345336914, 2.4485788345336914)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-3073.0))

# Test 1329
# --- translated method: test1329_dup1 ---
fDistribution0 = FDistribution(1.0E-9, 2051.32091374929)
double0 = fDistribution0.calculateNumericalVariance()
well1024a0 = Well1024a()
double1 = fDistribution0.density(1.0E-9)

# Test 1020
# --- translated method: test1020 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
double0 = fDistribution0.density(1.0E-9)

# Test 1081
# --- translated method: test1081 ---
fDistribution0 = FDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 1.549533655901835E-8, 1.549533655901835E-8, 1.549533655901835E-8)
double0 = fDistribution0.getSolverAbsoluteAccuracy()
well1024a0 = Well1024a(JLong(2147483648))
int0 = well1024a0.nextInt()
double1 = fDistribution0.density_original(6.390098458668406E-8)
double2 = fDistribution0.cumulativeProbability(1.549533655901835E-8)
double3 = fDistribution0.density(1.549533655901835E-8)

# Test 1082
# --- translated method: test1082 ---
fDistribution0 = FDistribution(3251.52342803, 3251.52342803, 3251.52342803)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-527)))
double1 = fDistribution0.getSupportUpperBound()
double2 = fDistribution0.density(3251.52342803)
double3 = fDistribution0.calculateNumericalVariance()
double4 = fDistribution0.density(Double.POSITIVE_INFINITY)
fDistribution0.reseedRandomGenerator((JLong(-128)))
double5 = fDistribution0.density_original(2475.006211607)
double6 = fDistribution0.density(609.69)

# Test 20
# --- translated method: test20_dup3 ---
fDistribution0 = FDistribution(3251.52342803, 3251.52342803, 3251.52342803)
long0 = JLong(0)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-527)))
double1 = fDistribution0.getSupportUpperBound()
double2 = fDistribution0.density(3251.52342803)
double3 = fDistribution0.calculateNumericalVariance()
double4 = fDistribution0.density(Double.POSITIVE_INFINITY)
fDistribution0.reseedRandomGenerator(JLong(9154082963658192752))
double5 = fDistribution0.density_original(2475.006211607)
double6 = fDistribution0.density(609.69)

# Test 1461
# --- translated method: test1461 ---
fDistribution0 = FDistribution(9.733296875162318E15, 9.733296875162318E15, 4845.257104389439)
double0 = fDistribution0.density(2.585424923859297E-4)

# Test 750
# --- translated method: test750 ---
double0 = 3263.064840482087
fDistribution0 = FDistribution(3263.064840482087, 2615.55131217)
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.density(1.0E-9)
double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double4 = fDistribution0.cumulativeProbability(3263.064840482087)
double5 = fDistribution0.density_original(0.0)
double6 = fDistribution0.inverseCumulativeProbability(0.0)
double7 = fDistribution0.density_original(379.941529644704)
double8 = fDistribution0.getNumericalVariance()
double9 = fDistribution0.density(3.610333312791256E161)

# Test 1490
# --- translated method: test1490 ---
double0 = 0.0
fDistribution0 = FDistribution(1.0E-9, 9.822874513787383E-9)
double1 = fDistribution0.density(9.822874513787383E-9)

# Test 1333
# --- translated method: test1333 ---
fDistribution0 = FDistribution(1.6158905774120608E-5, 1.6158905774120608E-5, 1.6158905774120608E-5)
double0 = fDistribution0.cumulativeProbability(0.5)
double1 = fDistribution0.inverseCumulativeProbability(1.6158905774120608E-5)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double2 = fDistribution0.density(9.733296871863052E15)

# Test 1253
# --- translated method: test1253 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
double1 = fDistribution0.density(5.515817703577808E-8)

# Test 1025
# --- translated method: test1025 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
double1 = fDistribution0.density(5.515817703577808E-8)

# Test 30
# --- translated method: test30 ---
fDistribution0 = FDistribution(1239.614134, 1.0, 2674.3458673988)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-1580)))
double2 = fDistribution0.density(1.0E-9)

# Test 24
# --- translated method: test24 ---
double0 = 3263.0471
fDistribution0 = FDistribution(3263.0471, 4845.257104389439)
double1 = fDistribution0.sample()
double2 = 835.97204077
double3 = fDistribution0.density(835.97204077)

# Test 2
# --- translated method: test2 ---
double0 = 5.515817703577808E-8
fDistribution0 = FDistribution(5.515817703577808E-8, 5.515817703577808E-8, 5.515817703577808E-8)
double1 = fDistribution0.density((-1605.0511047))

# Test 72
# --- translated method: test72 ---
jDKRandomGenerator0 = JDKRandomGenerator()
longStream0 = jDKRandomGenerator0.longs()
doubleStream0 = jDKRandomGenerator0.doubles()
double0 = 1370.42046544
double1 = (-162.7536781361)
fDistribution0 = FDistribution(jDKRandomGenerator0, 1370.42046544, 5.402252865260326E-227, (-162.7536781361))
double2 = fDistribution0.density(1370.42046544)

# Test 470
# --- translated method: test470 ---
fDistribution0 = FDistribution(1257.6172163848, 3165.489)
double0 = fDistribution0.density(1257.6172163848)

# Test 1939
# --- translated method: test1939 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double1 = fDistribution0.density_original(1.0867813691808503)
fDistribution0.reseedRandomGenerator((-1))
double2 = Double.POSITIVE_INFINITY
double3 = fDistribution0.density(Double.POSITIVE_INFINITY)

# Test 1823
# --- translated method: test1823 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.density_original(1.0867813691808503)
double2 = fDistribution0.cumulativeProbability(4.0)
long0 = JLong(0)
long1 = JLong(58)
fDistribution0.reseedRandomGenerator(JLong(58))
fDistribution1 = FDistribution(3587.71606, 1.0867813691808503, 0.5)
boolean1 = fDistribution1.isSupportConnected()
double3 = fDistribution0.density((-3.691100820545433E-8))
double4 = fDistribution1.density(4.0)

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
double8 = fDistribution0.density_original(506.0335936)
double9 = fDistribution0.density(1.0)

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
double9 = fDistribution0.density_original(506.0335936)
double10 = fDistribution0.density(1.0)

# Test 218
# --- translated method: test218 ---
fDistribution0 = FDistribution(971.8869824564125, 971.8869824564125)
double0 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.density_original(1.0867813691808503)
fDistribution0.reseedRandomGenerator((-1))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)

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
double6 = fDistribution0.density_original(506.0335936)
double7 = fDistribution0.density((-14.59031374564242))

# Test 578
# --- translated method: test578 ---
fDistribution0 = FDistribution(1227.5459395, 1227.5459395, 1227.5459395)
double0 = fDistribution0.cumulativeProbability(1227.5459395)
double1 = fDistribution0.density_original(4197.18529894657)
fDistribution0.reseedRandomGenerator(JLong(2047))
double2 = fDistribution0.density(JLong(2047))

# Test 592
# --- translated method: test592 ---
fDistribution0 = FDistribution(2.0, 0.9883712800844144)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(0.9883712800844144)

# Test 1591
# --- translated method: test1591_dup1 ---
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
double0 = fDistribution0.density(1.0E-9)

# Test 1751
# --- translated method: test1751 ---
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
double0 = fDistribution0.density(1.0E-9)
mersenneTwister0 = MersenneTwister()
mersenneTwister0.setSeed(JLong(2518))
double1 = 4.278478878300888E134
double2 = fDistribution0.density(365.0)

# Test 214
# --- translated method: test214 ---
double0 = 1153.023584632
fDistribution0 = FDistribution(1.4021126084134053E-4, 1153.023584632, 0.5)
double1 = fDistribution0.density(1.0E-9)

# Test 32
# --- translated method: test32_dup1 ---
double0 = 799.6766161976
fDistribution0 = FDistribution(799.6766161976, 799.6766161976, 799.6766161976)
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
double3 = Double.NaN
fDistribution0.reseedRandomGenerator((JLong(-677)))
double4 = fDistribution0.probability((-1718.74346404373), Double.NaN)
double5 = fDistribution0.density((-563.1120565127078))
