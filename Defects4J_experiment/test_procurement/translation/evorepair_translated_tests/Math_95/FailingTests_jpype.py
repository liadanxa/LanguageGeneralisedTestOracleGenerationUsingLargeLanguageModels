# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_95\FailingTests.java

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

# Test 148150
# --- translated method: test148150 ---
fDistributionImpl0 = FDistributionImpl(1.26967451324401, Double.NaN)
double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401)
double1 = fDistributionImpl0.getInitialDomain(1.26967451324401)
double2 = fDistributionImpl0.getInitialDomain(1.26967451324401)
fDistributionImpl1 = FDistributionImpl(1.26967451324401, Double.NaN)
fDistributionImpl1.setDenominatorDegreesOfFreedom(2.0)
double3 = fDistributionImpl0.getDomainUpperBound(318.1221738)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain((-1535.1490552))

# Test 147939
# --- translated method: test147939 ---
fDistributionImpl0 = FDistributionImpl(1.26967451324401, Double.NaN)
double0 = fDistributionImpl0.getInitialDomain((-2.6190838401581408E-5))
double1 = fDistributionImpl0.cumulativeProbability(1.26967451324401)
double2 = fDistributionImpl0.getInitialDomain(1.26967451324401)
double3 = fDistributionImpl0.cumulativeProbability((-34.3730882212004))
double4 = fDistributionImpl0.getInitialDomain(Double.NaN)
double5 = fDistributionImpl0.getInitialDomain(1.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.9459751485683414)
double6 = fDistributionImpl0.getDomainUpperBound(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 62298
# --- translated method: test62298 ---
fDistributionImpl0 = FDistributionImpl(1.26967451324401, Double.NaN)
double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401)
double1 = fDistributionImpl0.getInitialDomain(1.26967451324401)
double2 = fDistributionImpl0.cumulativeProbability((-34.3730882212004))
double3 = fDistributionImpl0.getInitialDomain(1.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.9459751485683414)
double4 = fDistributionImpl0.getDomainUpperBound(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 147732
# --- translated method: test147732 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 472
# --- translated method: test472 ---
fDistributionImpl0 = FDistributionImpl(1171.9404472899816, 1171.9404472899816)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
double0 = fDistributionImpl0.cumulativeProbability(2.0, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0)
double1 = fDistributionImpl0.cumulativeProbability((-1.643181065367639E-4), 1171.9404472899816)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-0.7103614220669363))

# Test 42
# --- translated method: test42 ---
fDistributionImpl0 = FDistributionImpl(2.1743961811521265E-4, 2.1743961811521265E-4)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.1743961811521265E-4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(470.6511871175)

# Test 91448
# --- translated method: test91448 ---
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double0 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double2 = fDistributionImpl0.getDomainLowerBound(2.0)
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl1 = FDistributionImpl(Double.NaN, 765.77528)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-610.7222537184))

# Test 91400
# --- translated method: test91400 ---
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double0 = fDistributionImpl0.getInitialDomain((-181.256873429053))
double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214)
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.inverseCumulativeProbability(1.0)
double5 = fDistributionImpl0.getDomainLowerBound((-2260.7923553))
double6 = fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY)
double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl1 = FDistributionImpl(765.77528, 1.5)
double8 = fDistributionImpl1.cumulativeProbability(1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 91223
# --- translated method: test91223 ---
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double0 = fDistributionImpl0.getInitialDomain((-181.256873429053))
double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214)
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.inverseCumulativeProbability(1.0)
double5 = fDistributionImpl0.getDomainLowerBound((-2260.7923553))
double6 = fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY)
double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl1 = FDistributionImpl(765.77528, 1.5)
double8 = fDistributionImpl1.cumulativeProbability(1.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(2.0)

# Test 5355
# --- translated method: test5355 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.5)

# Test 61987
# --- translated method: test61987 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.5711548559516164)
double1 = fDistributionImpl0.getInitialDomain(0.5711548559516164)
double2 = fDistributionImpl0.cumulativeProbability(1.9870253696234064)
double3 = fDistributionImpl0.getInitialDomain((-2121.444872398756))
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.cumulativeProbability(Double.NaN, (-2121.444872398756))
double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double6 = fDistributionImpl0.getInitialDomain(0.7274786305748896)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 1.7976931348623157E308)
double9 = fDistributionImpl1.getInitialDomain(431.45721946906485)
double10 = fDistributionImpl1.cumulativeProbability(502.512)
fDistributionImpl2 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(1.7976931348623157E308)

# Test 61421
# --- translated method: test61421 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(Double.NaN, Double.NaN)
double2 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN)
fDistributionImpl2 = FDistributionImpl(Double.NaN, Double.NaN)
double3 = fDistributionImpl2.getInitialDomain(Double.NaN)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double5 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.0868818559422591E-4)
double6 = fDistributionImpl0.getInitialDomain(Double.NaN)
fDistributionImpl3 = FDistributionImpl(3111.4600028248624, 1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl3.getInitialDomain((-2090.356853))

# Test 61411
# --- translated method: test61411 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756))
fDistributionImpl1 = FDistributionImpl(2.0008322323454224, 2.0008322323454224)
fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756))
double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN)
double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896)
double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
fDistributionImpl2 = FDistributionImpl(1.7976931348623157E308, 0.3333333333333333)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(0.7274786305748896)

# Test 7250
# --- translated method: test7250 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756))
fDistributionImpl1 = FDistributionImpl(2.0008322323454224, 2.0008322323454224)
fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756))
double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN)
double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896)
double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double7 = fDistributionImpl1.cumulativeProbability(4.652362892704858E-5)
fDistributionImpl2 = FDistributionImpl(Double.NaN, 1.7976931348623157E308)
double8 = fDistributionImpl2.getInitialDomain(431.45721946906485)
double9 = fDistributionImpl2.cumulativeProbability(502.512)
fDistributionImpl3 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl3.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 6733
# --- translated method: test6733 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.5711548559516164)
double1 = fDistributionImpl0.getInitialDomain(0.5711548559516164)
double2 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5)
double3 = fDistributionImpl0.getInitialDomain((-2121.444872398756))
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.cumulativeProbability(Double.NaN, (-2121.444872398756))
double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double6 = fDistributionImpl0.getInitialDomain(0.7274786305748896)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 1.7976931348623157E308)
double9 = fDistributionImpl1.getInitialDomain(431.45721946906485)
double10 = fDistributionImpl1.cumulativeProbability(502.512)
fDistributionImpl2 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(1.7976931348623157E308)

# Test 6140
# --- translated method: test6140 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain(0.0)
double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618)
double4 = fDistributionImpl0.getInitialDomain((-247.58412486))
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.000421297833535)
double5 = fDistributionImpl0.cumulativeProbability(1861.8, Double.NaN)
double6 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(668.7884979893523, 1.0)
double7 = fDistributionImpl1.cumulativeProbability(0.7274786305748896)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(296.52536912721973)

# Test 3736
# --- translated method: test3736 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(0.0)
double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756))
fDistributionImpl1 = FDistributionImpl(2.0008322323454224, 2.0008322323454224)
fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756))
double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN)
double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896)
double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
fDistributionImpl2 = FDistributionImpl(1410.70887891, 1.7976931348623157E308)
double7 = fDistributionImpl2.getInitialDomain(431.45721946906485)
double8 = fDistributionImpl2.cumulativeProbability(502.512)
fDistributionImpl3 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl3.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 807
# --- translated method: test807 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
double0 = fDistributionImpl0.cumulativeProbability(2156.056968249638)
double1 = fDistributionImpl0.cumulativeProbability(0.9995364053825563, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-2555.3781643416237))

# Test 2145
# --- translated method: test2145 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-1.0))
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = fDistributionImpl0.getInitialDomain((-688.098326))
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = fDistributionImpl0.cumulativeProbability(Double.NaN)
double5 = fDistributionImpl0.getInitialDomain_original(2.0)
double6 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 95
# --- translated method: test95 ---
fDistributionImpl0 = FDistributionImpl(0.9999999999999971, 0.9999999999999971)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.1743961811521265E-4)

# Test 1267
# --- translated method: test1267 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-0.3333333333333333))

# Test 13
# --- translated method: test13 ---
fDistributionImpl0 = FDistributionImpl(0.5, 0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2379.747)

# Test 431
# --- translated method: test431 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 27
# --- translated method: test27 ---
fDistributionImpl0 = FDistributionImpl(Double.NaN, 0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 1901
# --- translated method: test1901 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(562.2214565915854)

# Test 147
# --- translated method: test147 ---
fDistributionImpl0 = FDistributionImpl(1.0, 1.0)
double0 = fDistributionImpl0.getInitialDomain_original(1.0)
double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double2 = fDistributionImpl0.cumulativeProbability(2789.0)
double3 = fDistributionImpl0.cumulativeProbability(0.0, 315.8837778710433)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 39
# --- translated method: test39 ---
fDistributionImpl0 = FDistributionImpl(0.5, 0.5)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.5)
fDistributionImpl0.setDenominatorDegreesOfFreedom(0.5)
double0 = fDistributionImpl0.cumulativeProbability(0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 33
# --- translated method: test33_dup1 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, 2.0)
double0 = fDistributionImpl0.cumulativeProbability(2.0, Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 17
# --- translated method: test17 ---
fDistributionImpl0 = FDistributionImpl(3427.96788031, 3427.96788031)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double1 = fDistributionImpl0.getInitialDomain(3427.96788031)
double2 = fDistributionImpl0.getInitialDomain(1.0)
double3 = fDistributionImpl0.getInitialDomain_original(0.0)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0005837766347707)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 6709
# --- translated method: test6709 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain((-0.5))

# Test 5375
# --- translated method: test5375 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 2.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(384.84683263)

# Test 4847
# --- translated method: test4847 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(384.84683263)

# Test 9068
# --- translated method: test9068 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl1 = FDistributionImpl(Double.NaN, 1.9036129162332636)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(Double.NaN)

# Test 4772
# --- translated method: test4772 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
fDistributionImpl1 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain((-158.06722086545))

# Test 122402
# --- translated method: test122402 ---
fDistributionImpl0 = FDistributionImpl(1511.334442130374, 1511.334442130374)
double0 = fDistributionImpl0.cumulativeProbability(1511.334442130374, 1511.334442130374)
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = fDistributionImpl0.cumulativeProbability(1511.334442130374, 1511.334442130374)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double4 = fDistributionImpl0.cumulativeProbability((-202.67), (-202.67))
double5 = fDistributionImpl0.getInitialDomain(1511.334442130374)
double6 = fDistributionImpl0.cumulativeProbability(2940.287746825)
double7 = fDistributionImpl0.cumulativeProbability((-1551.7982334267035), (-1551.7982334267035))
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0)
double8 = fDistributionImpl0.inverseCumulativeProbability(0.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0013250873657777)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.0)

# Test 119327
# --- translated method: test119327 ---
fDistributionImpl0 = FDistributionImpl(1511.4182294747964, 1511.4182294747964)
double0 = fDistributionImpl0.cumulativeProbability(1511.4182294747964, 1511.4182294747964)
double1 = fDistributionImpl0.cumulativeProbability(1511.4182294747964, 1511.4182294747964)
double2 = fDistributionImpl0.cumulativeProbability((-202.67), (-202.67))
double3 = fDistributionImpl0.getInitialDomain(1511.4182294747964)
double4 = fDistributionImpl0.cumulativeProbability(2940.287746825)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0)
double5 = fDistributionImpl0.inverseCumulativeProbability(0.0)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0013250138105831)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-2910.0))

# Test 122229
# --- translated method: test122229 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 94
# --- translated method: test94 ---
fDistributionImpl0 = FDistributionImpl(0.5, 0.5)
double0 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-1926.55))

# Test 72
# --- translated method: test72 ---
fDistributionImpl0 = FDistributionImpl(3.399464998481189E-5, 3.399464998481189E-5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-4564.63077))

# Test 28
# --- translated method: test28 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-9.837447530487956E-5))

# Test 1217
# --- translated method: test1217 ---
fDistributionImpl0 = FDistributionImpl(1786.23592909689, 2.0)
double0 = fDistributionImpl0.cumulativeProbability((-3924.5906682269), 1.0893792763757495)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.39952356722366367)

# Test 21
# --- translated method: test21 ---
fDistributionImpl0 = FDistributionImpl(1.0E-14, 1.0E-14)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0E-14)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0E-14)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.0E-14)

# Test 71
# --- translated method: test71 ---
fDistributionImpl0 = FDistributionImpl(1908.0, 1.0)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.0)

# Test 1341
# --- translated method: test1341 ---
fDistributionImpl0 = FDistributionImpl(3.6899182659531625E-6, 2.0)
double0 = fDistributionImpl0.cumulativeProbability(1472.81188181664)
double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double2 = fDistributionImpl0.inverseCumulativeProbability(0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(587.8350466)

# Test 27
# --- translated method: test27_dup1 ---
fDistributionImpl0 = FDistributionImpl(1.0E-8, 1.0E-8)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 35
# --- translated method: test35_dup1 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-465.646738844876))

# Test 13
# --- translated method: test13_dup2 ---
fDistributionImpl0 = FDistributionImpl(2847.95312, 2847.95312)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2847.95312)
double0 = fDistributionImpl0.cumulativeProbability(2847.95312, 2847.95312)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2847.95312)
double1 = fDistributionImpl0.getInitialDomain(2847.95312)
double2 = fDistributionImpl0.cumulativeProbability(1.000702752264591)
double3 = fDistributionImpl0.getInitialDomain(2847.95312)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.000702752264591)
fDistributionImpl0.setDenominatorDegreesOfFreedom(3.399464998481189E-5)
double4 = fDistributionImpl0.getDomainUpperBound(1270.6)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-1481.0))

# Test 2433
# --- translated method: test2433 ---
fDistributionImpl0 = FDistributionImpl(1.0E-8, 1.0E-8)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.0E-8)

# Test 4079
# --- translated method: test4079 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-1635.4664566))

# Test 7
# --- translated method: test7 ---
fDistributionImpl0 = FDistributionImpl(1.0E-6, 1.0E-6)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.0E-6)

# Test 65
# --- translated method: test65 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = fDistributionImpl0.cumulativeProbability(0.0, 0.0)
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double3 = fDistributionImpl0.cumulativeProbability(158.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 27
# --- translated method: test27_dup2 ---
fDistributionImpl0 = FDistributionImpl(3.399464998481189E-5, 3.399464998481189E-5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 1964
# --- translated method: test1964 ---
fDistributionImpl0 = FDistributionImpl(1.5, 1.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.5)

# Test 738
# --- translated method: test738 ---
fDistributionImpl0 = FDistributionImpl(0.5, 1.580887032249125E-4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(1.0E-8)

# Test 478
# --- translated method: test478 ---
fDistributionImpl0 = FDistributionImpl(201.052854944, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 66423
# --- translated method: test66423 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 57885
# --- translated method: test57885 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 23700
# --- translated method: test23700 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(Double.NaN, 2.0)
double2 = fDistributionImpl1.getInitialDomain_original((-1.643181065367639E-4))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 22492
# --- translated method: test22492 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
fDistributionImpl1.setNumeratorDegreesOfFreedom(0.2)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.2)

# Test 20677
# --- translated method: test20677 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-3331.311499978176))

# Test 62104
# --- translated method: test62104 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 71499
# --- translated method: test71499 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 440
# --- translated method: test440 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
double0 = fDistributionImpl0.cumulativeProbability((-1.643181065367639E-4))
double1 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 62
# --- translated method: test62 ---
fDistributionImpl0 = FDistributionImpl(0.5, 0.5)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain((-1405.624176189074))

# Test 1166
# --- translated method: test1166 ---
fDistributionImpl0 = FDistributionImpl(0.9999999999999971, 0.9999999999999971)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(0.9999999999999971)

# Test 73903
# --- translated method: test73903 ---
fDistributionImpl0 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.2)
fDistributionImpl1 = FDistributionImpl(Double.NaN, Double.NaN)
fDistributionImpl2 = FDistributionImpl(1016.574598, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain((-429.7792))

# Test 72478
# --- translated method: test72478 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 72138
# --- translated method: test72138 ---
fDistributionImpl0 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.2)
fDistributionImpl1 = FDistributionImpl(2886.935083152352, 2.0)
double1 = fDistributionImpl0.cumulativeProbability(1.0E-14)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN)
double2 = fDistributionImpl0.getInitialDomain(789.7)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl1.getInitialDomain(Double.NaN)

# Test 21
# --- translated method: test21_dup1 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup15 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 69644
# --- translated method: test69644 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 21
# --- translated method: test21_dup2 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup16 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup1 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 76195
# --- translated method: test76195 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(268.0915519011792)

# Test 73063
# --- translated method: test73063 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 21
# --- translated method: test21_dup3 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup17 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup2 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 91226
# --- translated method: test91226 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.getInitialDomain(1.0)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 90757
# --- translated method: test90757 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
double1 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 89751
# --- translated method: test89751 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0, 0.0)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 73646
# --- translated method: test73646 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup18 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup3 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 69049
# --- translated method: test69049 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-59.59796035547549), 2.0655652803390607)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 65206
# --- translated method: test65206 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup19 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup4 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 70251
# --- translated method: test70251 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup20 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup5 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 72883
# --- translated method: test72883 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 21
# --- translated method: test21_dup4 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY)

# Test 3
# --- translated method: test3_dup21 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
fDistributionImpl2 = FDistributionImpl(2886.935083152352, 2.0)
fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352)
double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl2.getInitialDomain(Double.NaN)

# Test 24
# --- translated method: test24_dup6 ---
fDistributionImpl0 = FDistributionImpl(2.0, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(2.0)

# Test 69332
# --- translated method: test69332 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2.256944350557676)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 69146
# --- translated method: test69146 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
fDistributionImpl1.setNumeratorDegreesOfFreedom(204.5039494936544)
double0 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)

# Test 69093
# --- translated method: test69093 ---
fDistributionImpl0 = FDistributionImpl(0.2, 0.2)
double0 = fDistributionImpl0.cumulativeProbability(858.7511596102)
fDistributionImpl1 = FDistributionImpl(0.2, Double.POSITIVE_INFINITY)
double1 = fDistributionImpl1.inverseCumulativeProbability(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
fDistributionImpl0.getInitialDomain(Double.NaN)
