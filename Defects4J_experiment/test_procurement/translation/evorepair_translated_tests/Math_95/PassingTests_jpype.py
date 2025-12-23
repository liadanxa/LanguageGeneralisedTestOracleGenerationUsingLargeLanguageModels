# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_95\PassingTests.java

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
from org.apache.commons.math.distribution import FDistributionImpl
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

# Test 62609
# --- translated method: test62609 ---
fDistributionImpl0 = FDistributionImpl(1.26967451324401, Double.NaN)
double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401)
double1 = fDistributionImpl0.getInitialDomain(1.26967451324401)
double2 = fDistributionImpl0.cumulativeProbability(Double.NaN)
double3 = fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 66
# --- translated method: test66 ---
double0 = 257.0969
fDistributionImpl0 = FDistributionImpl(257.0969, 257.0969)
double1 = fDistributionImpl0.cumulativeProbability(385.67256, 385.67256)
double2 = fDistributionImpl0.getInitialDomain((-0.4919138160976202))

# Test 1091
# --- translated method: test1091 ---
double0 = 4391.9311519214
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214)
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.getInitialDomain(377.148838)
double6 = fDistributionImpl0.getInitialDomain((-83.51715065813107))

# Test 76
# --- translated method: test76 ---
fDistributionImpl0 = FDistributionImpl(358.793179103, 358.793179103)
fDistributionImpl0.setDenominatorDegreesOfFreedom(358.793179103)
fDistributionImpl0.setNumeratorDegreesOfFreedom(865.912)
double0 = fDistributionImpl0.getInitialDomain(865.912)

# Test 12
# --- translated method: test12 ---
fDistributionImpl0 = FDistributionImpl(14.136097974741746, 14.136097974741746)
double0 = fDistributionImpl0.cumulativeProbability(14.136097974741746, 14.136097974741746)
double1 = fDistributionImpl0.cumulativeProbability(14.136097974741746)
fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746)
double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double3 = 4.652362892704858E-5
double4 = fDistributionImpl0.getInitialDomain((-4334.71656823))
double5 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5)
double6 = fDistributionImpl0.cumulativeProbability(0.9999940249350625)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.4999955973461078)
double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double8 = fDistributionImpl0.getDomainUpperBound(0.4999955973461078)
double9 = fDistributionImpl0.getInitialDomain((-47.96091))

# Test 6
# --- translated method: test6 ---
double0 = 4391.9311519214
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double1 = fDistributionImpl0.cumulativeProbability((-3187.3280221))
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667)
double4 = 483.59644
fDistributionImpl0.setDenominatorDegreesOfFreedom(483.59644)
double5 = fDistributionImpl0.getInitialDomain(377.148838)
double6 = fDistributionImpl0.getInitialDomain((-83.51715065813107))

# Test 61703
# --- translated method: test61703 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain(0.0)
double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618)
double4 = fDistributionImpl0.cumulativeProbability(437.4502497681614)
double5 = fDistributionImpl0.getInitialDomain((-247.58412486))

# Test 6916
# --- translated method: test6916 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain(0.0)
double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618)
double4 = fDistributionImpl0.getInitialDomain((-247.58412486))

# Test 33
# --- translated method: test33 ---
double0 = 4882.751022463
fDistributionImpl0 = FDistributionImpl(4882.751022463, 1951.691)
double1 = fDistributionImpl0.cumulativeProbability(1951.691, 2225.0)
double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double3 = fDistributionImpl0.getInitialDomain(4882.751022463)

# Test 5
# --- translated method: test5 ---
fDistributionImpl0 = FDistributionImpl(2211.3091218, 743.8895887977)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2211.3091218)
double0 = fDistributionImpl0.getInitialDomain((-2842.5874795))

# Test 3
# --- translated method: test3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2420
# --- translated method: test2420 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-1.0))
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = fDistributionImpl0.getInitialDomain((-688.098326))
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = fDistributionImpl0.cumulativeProbability(Double.NaN)
double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double6 = fDistributionImpl0.getInitialDomain(0.0)

# Test 1633
# --- translated method: test1633 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-1.0))
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 89
# --- translated method: test89 ---
fDistributionImpl0 = FDistributionImpl(4105.6442002161, 4105.6442002161)
double0 = fDistributionImpl0.getInitialDomain(4105.6442002161)
double1 = fDistributionImpl0.getInitialDomain(4105.6442002161)

# Test 55
# --- translated method: test55 ---
fDistributionImpl0 = FDistributionImpl(0.5, 2730.280822035225)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2158.30171983878)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2730.280822035225)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2730.280822035225)
double0 = fDistributionImpl0.cumulativeProbability(288.7446, 2158.30171983878)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2371.31718563)
double1 = fDistributionImpl0.getInitialDomain((-224.7857))

# Test 45
# --- translated method: test45 ---
double0 = 907.31847518
fDistributionImpl0 = FDistributionImpl(6903.92438, 907.31847518)
double1 = fDistributionImpl0.cumulativeProbability(907.31847518)
double2 = fDistributionImpl0.getInitialDomain(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double4 = fDistributionImpl0.getInitialDomain(0.0)

# Test 37
# --- translated method: test37 ---
fDistributionImpl0 = FDistributionImpl(3992.14627246, 3992.14627246)
double0 = fDistributionImpl0.getInitialDomain((-188.13838))

# Test 3
# --- translated method: test3_dup1 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2025
# --- translated method: test2025 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = 1719.1138
fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138)
double2 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double3 = fDistributionImpl0.cumulativeProbability((-59.59796035547549))
fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138)
double4 = 2017.7054612
double5 = fDistributionImpl0.getDomainUpperBound((-1954.7998020664832))
double6 = 0.0
double7 = fDistributionImpl0.getInitialDomain(1976.84907245)

# Test 31
# --- translated method: test31 ---
fDistributionImpl0 = FDistributionImpl(1269.4794208, 1269.4794208)
double0 = (-1257.6524207445873)
double1 = fDistributionImpl0.cumulativeProbability((-1257.6524207445873))
double2 = 0.0
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.cumulativeProbability((-1154.0))
double5 = fDistributionImpl0.getInitialDomain((-1257.6524207445873))
double6 = fDistributionImpl0.getInitialDomain(0.0)
double7 = fDistributionImpl0.cumulativeProbability(0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1269.4794208)
double8 = fDistributionImpl0.getInitialDomain(1269.4794208)

# Test 3
# --- translated method: test3_dup2 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2643
# --- translated method: test2643 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(867.825)

# Test 1502
# --- translated method: test1502 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double4 = fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 1421
# --- translated method: test1421 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
double0 = fDistributionImpl0.getInitialDomain(1644.225441943277)

# Test 1293
# --- translated method: test1293 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
double0 = fDistributionImpl0.getInitialDomain(1644.225441943277)

# Test 955
# --- translated method: test955 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
double0 = fDistributionImpl0.getInitialDomain(1644.225441943277)

# Test 5
# --- translated method: test5_dup1 ---
double0 = 158.9
fDistributionImpl0 = FDistributionImpl(158.9, 158.9)
double1 = fDistributionImpl0.getInitialDomain(158.9)

# Test 3
# --- translated method: test3_dup3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 3068
# --- translated method: test3068 ---
fDistributionImpl0 = FDistributionImpl(4781.29734021, 4781.29734021)
double0 = fDistributionImpl0.cumulativeProbability(4781.29734021, 4781.29734021)
double1 = fDistributionImpl0.getInitialDomain(1.999088349706718)

# Test 2593
# --- translated method: test2593 ---
double0 = 383.190686
fDistributionImpl0 = FDistributionImpl(383.190686, 57.15623566586292)
double1 = fDistributionImpl0.getInitialDomain(57.15623566586292)

# Test 2080
# --- translated method: test2080 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 11
# --- translated method: test11 ---
double0 = 1031.1979554968502
fDistributionImpl0 = FDistributionImpl(1031.1979554968502, 1031.1979554968502)
double1 = fDistributionImpl0.getInitialDomain(1031.1979554968502)

# Test 3
# --- translated method: test3_dup4 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2344
# --- translated method: test2344 ---
fDistributionImpl0 = FDistributionImpl(527.67085, 14.136097974741746)
double0 = fDistributionImpl0.getInitialDomain(14.136097974741746)

# Test 89
# --- translated method: test89_dup1 ---
double0 = 1371.94586296872
fDistributionImpl0 = FDistributionImpl(1371.94586296872, 1371.94586296872)
double1 = 1012.0
double2 = fDistributionImpl0.cumulativeProbability(1012.0)
double3 = fDistributionImpl0.cumulativeProbability(0.0, 0.0)
double4 = fDistributionImpl0.getInitialDomain((-417.56613))

# Test 13
# --- translated method: test13_dup1 ---
double0 = 2302.7566775839
fDistributionImpl0 = FDistributionImpl(2302.7566775839, 2302.7566775839)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1617.3)
double1 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double2 = fDistributionImpl0.getInitialDomain(2302.7566775839)

# Test 3
# --- translated method: test3_dup5 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 3
# --- translated method: test3_dup6 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 104784
# --- translated method: test104784 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 104740
# --- translated method: test104740 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 7341
# --- translated method: test7341 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 11207
# --- translated method: test11207 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 1663
# --- translated method: test1663 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double2 = fDistributionImpl0.cumulativeProbability((-1.0))
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.getInitialDomain(0.0)
double6 = fDistributionImpl0.getInitialDomain((-688.098326))
double7 = fDistributionImpl0.getInitialDomain(Double.NaN)
double8 = fDistributionImpl0.getInitialDomain(0.0)

# Test 97
# --- translated method: test97 ---
double0 = 223.76400881051
fDistributionImpl0 = FDistributionImpl(223.76400881051, 743.19369)
double1 = fDistributionImpl0.cumulativeProbability(743.19369)
double2 = fDistributionImpl0.getInitialDomain(743.19369)

# Test 35
# --- translated method: test35 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, 1560.83966444)
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-5607.2747374191), (-703.45070514867))
double1 = fDistributionImpl0.getInitialDomain((-5607.2747374191))

# Test 25
# --- translated method: test25 ---
double0 = 3378.6768
fDistributionImpl0 = FDistributionImpl(3378.6768, 2036.1566)
double1 = 0.0
double2 = fDistributionImpl0.getInitialDomain(0.0)

# Test 3
# --- translated method: test3_dup7 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2293
# --- translated method: test2293 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = (-688.098326)
double4 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2
# --- translated method: test2 ---
double0 = 648.0055763
fDistributionImpl0 = FDistributionImpl(648.0055763, 648.0055763)
double1 = fDistributionImpl0.getInitialDomain(648.0055763)

# Test 163030
# --- translated method: test163030 ---
fDistributionImpl0 = FDistributionImpl(1.0E-14, 57.15623566586292)
double0 = fDistributionImpl0.cumulativeProbability(3133.094500091)
double1 = fDistributionImpl0.cumulativeProbability(1.000000000000005)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY)
double2 = fDistributionImpl0.getInitialDomain_original(742.05792)
double3 = fDistributionImpl0.getInitialDomain((-1800.9))

# Test 43
# --- translated method: test43 ---
double0 = 1753.0
fDistributionImpl0 = FDistributionImpl(1753.0, 1753.0)
double1 = fDistributionImpl0.getInitialDomain(1753.0)

# Test 3
# --- translated method: test3_dup8 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 451
# --- translated method: test451 ---
double0 = 1344.485143
fDistributionImpl0 = FDistributionImpl(1344.485143, 1344.485143)
double1 = fDistributionImpl0.getDomainUpperBound((-890.888370539))
double2 = fDistributionImpl0.getInitialDomain((-890.888370539))
double3 = 0.5
double4 = fDistributionImpl0.getInitialDomain(0.5)

# Test 37
# --- translated method: test37_dup1 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = 60.92217055
double2 = fDistributionImpl0.getInitialDomain(60.92217055)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055)
fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055)
double4 = fDistributionImpl0.getInitialDomain(60.92217055)
double5 = fDistributionImpl0.getInitialDomain(1.0339430808697525)

# Test 17
# --- translated method: test17_dup1 ---
double0 = 2473.01032782
fDistributionImpl0 = FDistributionImpl(2473.01032782, 2.1743961811521265E-4)
double1 = 5473.03
fDistributionImpl0.setNumeratorDegreesOfFreedom(5473.03)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1082.1371301241384)
double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double3 = (-1372.7347939339138)
double4 = fDistributionImpl0.cumulativeProbability((-1372.7347939339138))
double5 = 643.0
double6 = fDistributionImpl0.cumulativeProbability((-5326.120786490073))
double7 = fDistributionImpl0.getInitialDomain(0.0)
double8 = (-9.837447530487956E-5)
double9 = fDistributionImpl0.cumulativeProbability((-9.837447530487956E-5))
double10 = fDistributionImpl0.getInitialDomain(2.1743961811521265E-4)
double11 = fDistributionImpl0.getInitialDomain((-1.0))
double12 = fDistributionImpl0.getInitialDomain(1482.1502)

# Test 3
# --- translated method: test3_dup9 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 1754
# --- translated method: test1754 ---
double0 = 1.0
fDistributionImpl0 = FDistributionImpl(1.0, 1.0)
double1 = 1792.9304
fDistributionImpl0.setNumeratorDegreesOfFreedom(1792.9304)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1792.9304)
double2 = fDistributionImpl0.inverseCumulativeProbability(1.0)
double3 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 886
# --- translated method: test886 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 37
# --- translated method: test37_dup2 ---
fDistributionImpl0 = FDistributionImpl(1295.66, 1295.66)
double0 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double1 = fDistributionImpl0.getInitialDomain(1295.66)

# Test 3
# --- translated method: test3_dup10 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 19
# --- translated method: test19 ---
fDistributionImpl0 = FDistributionImpl(1956.993583, 1956.993583)
double0 = fDistributionImpl0.getInitialDomain(1956.993583)

# Test 3
# --- translated method: test3_dup11 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 4919
# --- translated method: test4919 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 936
# --- translated method: test936 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 437
# --- translated method: test437 ---
double0 = 561.560399
fDistributionImpl0 = FDistributionImpl(561.560399, 561.560399)
double1 = 1.0E-15
double2 = 3463.442
double3 = 1.0E-8
double4 = fDistributionImpl0.cumulativeProbability(1.0E-8, 561.560399)
double5 = fDistributionImpl0.getInitialDomain(3463.442)

# Test 13
# --- translated method: test13_dup3 ---
double0 = 57.15623566586292
double1 = 812.6011965277986
fDistributionImpl0 = FDistributionImpl(57.15623566586292, 812.6011965277986)
double2 = Double.POSITIVE_INFINITY
double3 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup12 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 86228
# --- translated method: test86228 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain((-1.0))
double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)
double2 = fDistributionImpl0.cumulativeProbability((-3837.81207))
double3 = fDistributionImpl0.cumulativeProbability(447.1)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double5 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double6 = fDistributionImpl0.getDomainUpperBound(1466.2483818)
double7 = fDistributionImpl0.cumulativeProbability((-48.060788743))
double8 = fDistributionImpl0.getInitialDomain((-158.19))

# Test 86130
# --- translated method: test86130 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain((-1.0))
double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 85836
# --- translated method: test85836 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(2074.5208935)
double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 1478
# --- translated method: test1478 ---
double0 = Double.POSITIVE_INFINITY
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 587
# --- translated method: test587 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 47
# --- translated method: test47 ---
double0 = 4183.4929675615
fDistributionImpl0 = FDistributionImpl(4183.4929675615, 4183.4929675615)
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = fDistributionImpl0.getInitialDomain(4183.4929675615)
double3 = fDistributionImpl0.getInitialDomain((-1863.38301397))
fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615)
double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615)
double5 = 0.0
double6 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double7 = fDistributionImpl0.getInitialDomain_original(90.0)
double8 = fDistributionImpl0.getInitialDomain(0.0)

# Test 9
# --- translated method: test9 ---
double0 = 330.181656666
fDistributionImpl0 = FDistributionImpl(330.181656666, 330.181656666)
double1 = fDistributionImpl0.getInitialDomain(1.0E-14)

# Test 7
# --- translated method: test7_dup1 ---
double0 = 1014.06820820573
fDistributionImpl0 = FDistributionImpl(1014.06820820573, 1014.06820820573)
double1 = 0.0
double2 = fDistributionImpl0.cumulativeProbability(6.283185307179586)
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.getInitialDomain(0.0)

# Test 3
# --- translated method: test3_dup13 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 2244
# --- translated method: test2244 ---
fDistributionImpl0 = FDistributionImpl(98.0387, 98.0387)
double0 = fDistributionImpl0.getInitialDomain((-3553.726059951622))
double1 = fDistributionImpl0.getInitialDomain((-60.085493396))
double2 = fDistributionImpl0.getInitialDomain(98.0387)

# Test 756
# --- translated method: test756 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)

# Test 456
# --- translated method: test456 ---
fDistributionImpl0 = FDistributionImpl(98.0387, 98.0387)
double0 = fDistributionImpl0.getInitialDomain((-3553.726059951622))
double1 = fDistributionImpl0.getInitialDomain((-60.085493396))
double2 = fDistributionImpl0.getInitialDomain(98.0387)
fDistributionImpl0.setDenominatorDegreesOfFreedom(98.0387)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.5)
fDistributionImpl0.setNumeratorDegreesOfFreedom(98.0387)
double4 = fDistributionImpl0.cumulativeProbability(1.0208249382800891, 1.0208249382800891)
double5 = fDistributionImpl0.getInitialDomain_original(98.0387)
double6 = fDistributionImpl0.getInitialDomain(1.0208249382800891)
double7 = fDistributionImpl0.cumulativeProbability(1.000894508572115, 1546.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.49823859053640607)
double8 = fDistributionImpl0.getInitialDomain((-275.0))

# Test 241
# --- translated method: test241 ---
fDistributionImpl0 = FDistributionImpl(3567.070228, 3567.070228)
double0 = fDistributionImpl0.getInitialDomain(3567.070228)
double1 = fDistributionImpl0.getInitialDomain(1.0)

# Test 19
# --- translated method: test19_dup1 ---
double0 = 2726.79063
fDistributionImpl0 = FDistributionImpl(2726.79063, 2726.79063)
double1 = (-3109.72532003436)
double2 = fDistributionImpl0.getInitialDomain(0.5)

# Test 3
# --- translated method: test3_dup14 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.getInitialDomain((-688.098326))

# Test 3413
# --- translated method: test3413 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
double1 = fDistributionImpl0.getInitialDomain((-3788.030441864))

# Test 414
# --- translated method: test414 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = 0.0
double1 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double2 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5)
double3 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double5 = fDistributionImpl0.getInitialDomain(0.0)
double6 = fDistributionImpl0.getInitialDomain(0.0)

# Test 92
# --- translated method: test92 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.getInitialDomain((-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = fDistributionImpl0.getDomainLowerBound(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
double9 = fDistributionImpl0.getInitialDomain(1.0)

# Test 18
# --- translated method: test18 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
double1 = fDistributionImpl0.getInitialDomain((-2143.11600917))

# Test 16
# --- translated method: test16 ---
fDistributionImpl0 = FDistributionImpl(38.1774941, 38.1774941)
double0 = fDistributionImpl0.inverseCumulativeProbability(1.0E-14)
double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double3 = (-770.882471581826)
double4 = 0.0
double5 = fDistributionImpl0.getInitialDomain(38.1774941)

# Test 73206
# --- translated method: test73206 ---
double0 = 2.0199858666467225
fDistributionImpl0 = FDistributionImpl(2.0199858666467225, 2.0199858666467225)
double1 = 1620.7031795447378
double2 = fDistributionImpl0.getInitialDomain(2.0199858666467225)

# Test 1395
# --- translated method: test1395 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
double1 = fDistributionImpl0.getInitialDomain((-2143.11600917))

# Test 42
# --- translated method: test42_dup1 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
double1 = fDistributionImpl0.getInitialDomain((-2143.11600917))

# Test 36
# --- translated method: test36 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.getInitialDomain((-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = fDistributionImpl0.getDomainLowerBound(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
double9 = fDistributionImpl0.getInitialDomain(1.0)

# Test 33
# --- translated method: test33_dup2 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double1 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5)
double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = fDistributionImpl0.getInitialDomain(0.0)
double5 = fDistributionImpl0.getInitialDomain(0.0)

# Test 27
# --- translated method: test27_dup3 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
double1 = fDistributionImpl0.getInitialDomain((-3788.030441864))

# Test 74788
# --- translated method: test74788 ---
fDistributionImpl0 = FDistributionImpl(1668.367853, 212.5039494936544)
double0 = fDistributionImpl0.getInitialDomain(1668.367853)

# Test 74645
# --- translated method: test74645 ---
fDistributionImpl0 = FDistributionImpl(2.0655652803390607, 2.0655652803390607)
double0 = fDistributionImpl0.cumulativeProbability(981.0)
double1 = fDistributionImpl0.cumulativeProbability(981.0)
double2 = fDistributionImpl0.getInitialDomain((-2928.880380501803))

# Test 62
# --- translated method: test62_dup1 ---
double0 = 93.6964556054862
fDistributionImpl0 = FDistributionImpl(93.6964556054862, 93.6964556054862)
double1 = fDistributionImpl0.getInitialDomain_original(93.6964556054862)
double2 = fDistributionImpl0.getInitialDomain(0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0218110938617386)
double3 = fDistributionImpl0.getInitialDomain(0.0)

# Test 42
# --- translated method: test42_dup2 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
double1 = fDistributionImpl0.getInitialDomain((-2143.11600917))

# Test 36
# --- translated method: test36_dup1 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.getInitialDomain((-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = fDistributionImpl0.getDomainLowerBound(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
double9 = fDistributionImpl0.getInitialDomain(1.0)

# Test 33
# --- translated method: test33_dup3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double1 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5)
double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = fDistributionImpl0.getInitialDomain(0.0)
double5 = fDistributionImpl0.getInitialDomain(0.0)

# Test 27
# --- translated method: test27_dup4 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
double1 = fDistributionImpl0.getInitialDomain((-3788.030441864))
