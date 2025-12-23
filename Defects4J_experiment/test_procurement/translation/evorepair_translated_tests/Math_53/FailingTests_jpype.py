# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_53\FailingTests.java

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
from org.apache.commons.math.complex import Complex
from org.apache.commons.math.complex import ComplexField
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

# Test 10410
# --- translated method: test10410 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = Complex.NaN
complex3 = Complex.ONE
complex4 = complex3.sin()
complex5 = complex1.asin()
complex6 = complex4.add(complex0)
complex7 = Complex.I
int0 = complex7.hashCode()
complex8 = complex7.conjugate()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex6.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 9718
# --- translated method: test9718 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = complex1.ZERO.asin()
complex3 = complex0.sqrt1z()
complex4 = complex2.INF.tanh()
boolean0 = complex3.isNaN()
complex5 = complex3.I.divide(complex2)
complexField0 = complex0.NaN.getField()
complex6 = complex1.sqrt1z()
complex7 = complex0.asin()
boolean1 = complex2.isNaN()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex3)

# Test 8954
# --- translated method: test8954 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = complex1.ZERO.asin()
complex3 = complex0.sqrt1z()
boolean0 = complex3.isNaN()
complexField0 = complex0.NaN.getField()
complex4 = complex1.sqrt1z()
complex5 = complex0.asin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex4)

# Test 10556
# --- translated method: test10556 ---
complex0 = Complex.INF
complex1 = complex0.sqrt1z()
complex2 = Complex.I
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex2)

# Test 8660
# --- translated method: test8660 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = complex0.sqrt1z()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex2)

# Test 5787
# --- translated method: test5787 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = Complex.NaN
complex3 = complex0.sqrt1z()
boolean0 = complex3.isNaN()
complex4 = complex0.asin()
complex5 = complex2.add_original(complex3)
complex6 = Complex.INF
complex7 = complex6.multiply(complex5)
double0 = complex6.ZERO.getArgument()
complex8 = complex0.acos()
complex9 = complex6.subtract(complex2)
object0 = complex5.readResolve()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex1)

# Test 6192
# --- translated method: test6192 ---
complex0 = Complex.I
complex1 = Complex.ZERO
complex2 = Complex.NaN
boolean0 = complex2.isInfinite()
complex3 = complex0.atan()
complex4 = complex0.log()
complex5 = complex3.sinh()
complex6 = Complex.ONE
double0 = complex6.getArgument()
double1 = complex5.getArgument()
complex7 = complex3.exp()
complex8 = Complex.INF
complex9 = Complex(0.8813735870195429, Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex9.add(complex6)

# Test 1293
# --- translated method: test1293 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.asin()
complex2 = complex1.ZERO.asin()
complex3 = complex0.sqrt1z()
boolean0 = complex3.isNaN()
complexField0 = complex0.NaN.getField()
complex4 = complex0.ZERO.negate()
complexField1 = complex0.getField()
complex5 = complex0.add(complex3)
complex6 = Complex.INF
complex7 = complex6.pow(complex0)
complex8 = complex3.divide(complex6)
double0 = complex8.getImaginary()
complex9 = complex0.INF.negate()
object0 = complex4.readResolve()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex2)

# Test 781
# --- translated method: test781 ---
complex0 = Complex.INF
complex1 = complex0.sqrt1z()
complex2 = complex0.divide(complex1)
complex3 = complex2.ZERO.exp()
complex4 = complex0.multiply(complex1)
complex5 = complex4.sqrt()
object0 = complex0.readResolve()
complex6 = Complex.ZERO
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex6)

# Test 88
# --- translated method: test88 ---
complex0 = Complex.INF
complex1 = complex0.sqrt1z()
complex2 = complex0.multiply(complex1)
complex3 = complex2.sqrt()
object0 = complex0.readResolve()
complex4 = Complex.ZERO
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex4)

# Test 82
# --- translated method: test82 ---
complex0 = Complex(1843.519835, 1843.519835)
complex1 = complex0.tan()
complex2 = complex1.sinh()
complex3 = complex0.createComplex(1843.519835, 1843.519835)
complex4 = complex3.acos()
complex5 = complex4.ZERO.pow(complex3)
complex6 = complex5.INF.tan()
int0 = complex5.ZERO.hashCode()
complex7 = complex4.INF.negate()
complex8 = complex7.I.cos()
complex9 = complex8.ZERO.conjugate()
complex10 = complex4.ONE.asin()
object0 = complex4.INF.readResolve()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex4.add(complex1)

# Test 8997
# --- translated method: test8997 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = complex2.negate()
complex6 = Complex.NaN
complex7 = complex6.sin()
double0 = complex6.abs()
complex8 = complex5.conjugate()
string0 = complex2.toString()
complex9 = complex7.sinh()
complex10 = complex3.tan()
complex11 = complex0.cosh()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex9.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 8657
# --- translated method: test8657 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = Complex.INF
complex6 = complex3.negate()
complex7 = complex5.INF.log()
complexField0 = complex4.getField()
complex8 = complex4.NaN.divide(complex3)
complex9 = complex8.INF.asin()
complex10 = complex6.asin()
complex11 = complex10.INF.multiply(complex5)
complex12 = complex0.tan()
complex13 = complex12.ONE.negate()
complex14 = complex0.conjugate()
complex15 = complex1.conjugate()
complex16 = complex3.sin()
complex17 = complex11.conjugate()
complex18 = complex2.add_original(complex5)
complex19 = complex13.cos()
complex20 = complex4.asin()
complex21 = complex14.tanh()
complex22 = complex19.conjugate()
complex23 = Complex.ZERO
complex24 = Complex.INF
complex25 = complex24.divide(complex2)
complex26 = complex18.tan()
double0 = complex8.getImaginary()
complex27 = Complex((-424.0), Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex27.add(complex16)

# Test 8320
# --- translated method: test8320 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = complex4.I.tan()
complex6 = complex5.INF.log()
complexField0 = complex4.getField()
complex7 = complex4.NaN.divide(complex3)
complex8 = complex7.INF.asin()
complex9 = complex5.asin()
complex10 = complex9.INF.multiply(complex5)
complex11 = complex0.tan()
complex12 = complex11.ONE.negate()
complex13 = complex0.conjugate()
complex14 = complex13.ONE.sin()
complex15 = complex13.NaN.conjugate()
complex16 = complex15.INF.add_original(complex9)
complex17 = complex14.cos()
complex18 = complex11.ZERO.asin()
complex19 = complex14.tanh()
complex20 = complex2.conjugate()
complex21 = Complex.NaN
complex22 = complex0.divide(complex3)
complex23 = complex21.tan()
double0 = complex11.getImaginary()
complex24 = Complex(Double.NaN, 857.794112)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex24.add(complex0)

# Test 8274
# --- translated method: test8274 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = complex4.I.tan()
complex6 = complex3.negate()
complex7 = complex5.INF.log()
complexField0 = complex4.getField()
complex8 = complex4.NaN.divide(complex3)
complex9 = complex8.INF.asin()
complex10 = complex6.asin()
complex11 = complex10.INF.multiply(complex5)
complex12 = complex0.tan()
complex13 = complex12.ONE.negate()
complex14 = complex0.conjugate()
complex15 = complex1.conjugate()
complex16 = complex3.sin()
complex17 = complex11.conjugate()
complex18 = complex2.add_original(complex5)
complex19 = complex13.cos()
complex20 = complex4.asin()
complex21 = complex14.tanh()
complex22 = complex19.conjugate()
complex23 = Complex.NaN
complex24 = Complex.INF
complex25 = complex24.divide(complex2)
complex26 = complex18.tan()
double0 = complex8.getImaginary()
complex27 = Complex((-424.0), Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex27.add(complex16)

# Test 7780
# --- translated method: test7780 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = complex4.I.tan()
complex6 = Complex.ONE
complex7 = complex5.INF.log()
complexField0 = complex4.getField()
complex8 = complex4.NaN.divide(complex3)
complex9 = complex5.INF.negate()
complex10 = complex8.INF.asin()
complex11 = complex6.asin()
complex12 = complex11.INF.multiply(complex5)
complex13 = complex0.tan()
complex14 = complex13.ONE.negate()
complex15 = complex0.conjugate()
complex16 = complex15.ONE.sin()
complex17 = complex15.NaN.conjugate()
complex18 = complex17.INF.add_original(complex11)
complex19 = complex18.ZERO.pow(complex0)
complex20 = complex16.cos()
complex21 = complex13.ZERO.asin()
complex22 = complex16.tanh()
complex23 = complex2.conjugate()
complex24 = Complex.NaN
complex25 = complex0.divide(complex6)
complex26 = complex24.tan()
double0 = complex13.getImaginary()
complex27 = Complex(Double.NaN, 857.794112)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex27.add(complex0)

# Test 7616
# --- translated method: test7616 ---
complex0 = Complex.INF
complex1 = complex0.INF.acos()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ZERO.multiply(1.176342548272881E-8)
boolean0 = complex0.isInfinite()
complex4 = complex0.atan()
int0 = complex4.ONE.hashCode()
complex5 = complex4.I.tan()
complex6 = complex5.INF.log()
complexField0 = complex4.getField()
complex7 = complex4.NaN.divide(complex3)
complex8 = complex7.INF.asin()
complex9 = complex5.asin()
complex10 = complex9.INF.multiply(complex5)
complex11 = complex0.tan()
complex12 = complex11.ONE.negate()
complex13 = complex0.conjugate()
complex14 = complex13.ONE.sin()
complex15 = complex13.NaN.conjugate()
complex16 = complex15.INF.add_original(complex9)
complex17 = complex14.cos()
complex18 = complex11.ZERO.asin()
complex19 = complex18.INF.multiply(complex0)
complex20 = complex14.tanh()
complex21 = complex2.conjugate()
complex22 = Complex.NaN
complex23 = complex0.divide(complex3)
complex24 = complex22.tan()
double0 = complex11.getImaginary()
complex25 = Complex(Double.NaN, 857.794112)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex25.add(complex0)

# Test 5408
# --- translated method: test5408 ---
complex0 = Complex.INF
string0 = complex0.toString()
complex1 = complex0.conjugate()
complex2 = complex1.add(complex0)
boolean0 = complex1.isInfinite()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.add(complex2)

# Test 889
# --- translated method: test889 ---
complex0 = Complex.ZERO
complex1 = complex0.cosh()
complex2 = complex1.I.cosh()
complex3 = complex1.subtract(complex0)
complex4 = complex3.negate()
complex5 = complex4.ZERO.log()
complex6 = complex3.sqrt1z()
complex7 = Complex.I
complex8 = complex3.add_original(complex7)
double0 = complex8.INF.getArgument()
complex9 = complex4.sinh()
complex10 = complex8.add(complex0)
complex11 = complex8.add(complex2)
complex12 = complex6.I.sqrt1z()
complex13 = complex10.NaN.sqrt()
string0 = complex7.toString()
complex14 = complex8.NaN.tanh()
complex15 = complex1.acos()
complex16 = complex10.acos()
complex17 = complex1.subtract(complex6)
complex18 = complex2.add_original(complex8)
int0 = complex7.hashCode()
complex19 = complex3.NaN.asin()
double1 = complex7.getReal()
complex20 = complex5.cosh()
complex21 = complex12.sin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex20.add(complex0)

# Test 625
# --- translated method: test625 ---
complex0 = Complex.INF
complex1 = Complex.I
complex2 = complex1.I.sin()
complex3 = complex2.ONE.divide(complex1)
complex4 = complex0.add(complex1)
complex5 = complex4.ZERO.cos()
int0 = complex4.hashCode()
complex6 = complex4.exp()
complex7 = Complex.ONE
complex8 = complex7.tanh()
complex9 = complex4.cos()
complex10 = complex8.subtract(complex2)
complex11 = complex7.createComplex((-542.9), (-542.9))
int1 = complex9.hashCode()
complex12 = complex6.atan()
complex13 = complex0.sqrt1z()
complex14 = complex2.tanh()
complex15 = complex2.conjugate()
complex16 = complex7.createComplex((-542.9), (-542.9))
complex17 = complex9.divide(complex1)
complex18 = complex11.tan()
double0 = complex9.getImaginary()
complex19 = Complex(Double.NaN, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex19.add(complex3)

# Test 1656
# --- translated method: test1656 ---
complex0 = Complex.ONE
complex1 = complex0.ZERO.asin()
double0 = complex0.NaN.getArgument()
complex2 = complex1.tanh()
complex3 = complex1.add(complex2)
complex4 = complex1.tanh()
complex5 = complex2.log()
complex6 = complex3.asin()
complex7 = complex1.multiply(complex5)
complex8 = complex7.conjugate()
complex9 = complex3.createComplex((-990.781653), (-990.781653))
complex10 = complex5.add_original(complex7)
int0 = complex9.hashCode()
complex11 = complex10.tanh()
complexField0 = complex11.getField()
complex12 = complex10.NaN.exp()
complex13 = complex12.INF.sqrt()
complex14 = Complex.ONE
complex15 = complex10.divide(complex14)
complex16 = complex10.conjugate()
complex17 = complex8.asin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex6)

# Test 3965
# --- translated method: test3965 ---
complex0 = Complex.INF
double0 = complex0.getReal()
double1 = complex0.I.getArgument()
complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37))
string0 = complex1.toString()
complex2 = Complex.ZERO
int0 = complex2.hashCode()
complex3 = complex0.add(complex2)
int1 = complex2.NaN.hashCode()
complex4 = complex0.conjugate()
complex5 = complex3.I.cos()
complex6 = complex3.atan()
complexField0 = complex6.getField()
double2 = complex4.getImaginary()
double3 = complex2.INF.abs()
complex7 = Complex.I
complex8 = complex3.sqrt1z()
complex9 = complex4.INF.subtract(complex6)
double4 = complex9.I.abs()
complex10 = complex9.INF.multiply(complex1)
complex11 = complex1.acos()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex4)

# Test 3539
# --- translated method: test3539 ---
complex0 = Complex.INF
double0 = complex0.getReal()
complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37))
string0 = complex1.toString()
complex2 = Complex.ZERO
int0 = complex2.hashCode()
complex3 = complex0.add(complex2)
int1 = complex2.NaN.hashCode()
complex4 = complex0.conjugate()
complex5 = complex3.atan()
complexField0 = complex5.getField()
double1 = complex4.getImaginary()
double2 = complex2.INF.abs()
complex6 = complex3.cos()
complex7 = complex3.sqrt1z()
complex8 = complex4.INF.subtract(complex5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex7.add(complex4)

# Test 6
# --- translated method: test6 ---
complex0 = Complex.INF
double0 = complex0.getReal()
double1 = complex0.I.getArgument()
complex1 = complex0.NaN.createComplex(Double.POSITIVE_INFINITY, (-693.37))
string0 = complex1.toString()
complex2 = Complex.ZERO
int0 = complex2.hashCode()
complex3 = complex0.add(complex2)
int1 = complex2.NaN.hashCode()
complex4 = complex0.conjugate()
complex5 = complex3.I.cos()
complex6 = complex3.atan()
complexField0 = complex6.getField()
double2 = complex4.getImaginary()
double3 = complex2.INF.abs()
complex7 = complex3.cos()
complex8 = complex3.sqrt1z()
complex9 = complex4.INF.subtract(complex6)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex4)

# Test 3427
# --- translated method: test3427 ---
complex0 = Complex.ZERO
complex1 = complex0.ZERO.acos()
int0 = complex1.I.hashCode()
complex2 = complex0.asin()
complex3 = complex1.ZERO.pow(complex0)
double0 = complex0.ONE.abs()
complex4 = complex3.ZERO.divide(complex1)
double1 = complex0.NaN.abs()
complex5 = Complex.I
double2 = complex2.getReal()
complex6 = Complex.ZERO
complexField0 = complex5.getField()
boolean0 = complex0.isNaN()
complex7 = Complex.ZERO
complex8 = Complex.ONE
complex9 = complex8.sqrt1z()
complex10 = complex2.add_original(complex0)
complex11 = complex10.cosh()
complex12 = Complex.NaN
complex13 = complex12.sin()
complex14 = complex1.negate()
complex15 = Complex((-731.7966), 0.0)
complex16 = complex15.sinh()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex15.add(complex16)

# Test 1953
# --- translated method: test1953 ---
complex0 = Complex((-1620.495224138938), 1705.0109256814)
object0 = complex0.readResolve()
double0 = complex0.getReal()
complex1 = complex0.tan()
complex2 = complex1.INF.tan()
complex3 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.I.add(complex1)

# Test 3402
# --- translated method: test3402 ---
complex0 = Complex((-5775.66579), (-5775.66579))
complex1 = Complex.NaN
complex2 = complex0.pow(complex1)
complex3 = complex0.ZERO.sinh()
complex4 = complex1.I.asin()
complex5 = complex4.ONE.add_original(complex0)
object0 = complex0.ZERO.readResolve()
complex6 = complex0.tanh()
complex7 = complex1.log()
complex8 = Complex((-5775.66579), (-5775.66579))
complex9 = complex8.cosh()
complex10 = Complex.ONE
complex11 = complex10.pow(complex9)
complex12 = complex9.conjugate()
complex13 = Complex.ZERO
boolean0 = complex13.equals(complex0)
string0 = complex4.toString()
double0 = complex8.getReal()
complex14 = Complex.INF
complex15 = complex14.add_original(complex0)
complex16 = complex8.exp()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex6.add(complex9)

# Test 1518
# --- translated method: test1518 ---
complex0 = Complex((-1620.495224138938), 1705.0109256814)
object0 = complex0.readResolve()
double0 = complex0.getReal()
complex1 = complex0.tan()
complex2 = complex1.INF.tan()
complex3 = complex1.subtract(complex0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.I.add(complex1)

# Test 5132
# --- translated method: test5132 ---
complex0 = Complex.INF
string0 = complex0.toString()
complex1 = complex0.acos()
complex2 = complex1.ZERO.add_original(complex0)
boolean0 = complex0.isNaN()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4872
# --- translated method: test4872 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.acos()
complex3 = complex1.ZERO.sqrt1z()
complex4 = complex0.asin()
object0 = complex4.NaN.readResolve()
complex5 = complex0.add_original(complex4)
complex6 = complex5.NaN.atan()
complex7 = complex0.NaN.pow(complex1)
complex8 = Complex.I
complex9 = complex8.negate()
double0 = complex2.getImaginary()
double1 = complex0.getArgument()
complex10 = complex9.sin()
complex11 = complex9.ZERO.multiply(0.7853981633974483)
complex12 = complex7.sinh()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex1)

# Test 4759
# --- translated method: test4759 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.acos()
complex3 = complex1.ZERO.sqrt1z()
complex4 = complex0.asin()
complex5 = complex0.add_original(complex4)
complex6 = complex5.NaN.atan()
complex7 = Complex.I
complex8 = complex3.negate()
double0 = complex2.getImaginary()
complex9 = complex8.sin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex9.add(complex1)

# Test 2899
# --- translated method: test2899 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
string0 = complex0.toString()
string1 = complex0.NaN.toString()
complex2 = complex1.acos()
double0 = complex2.NaN.getArgument()
complex3 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex1)

# Test 5288
# --- translated method: test5288 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.I.negate()
complexField0 = complex1.INF.getField()
complex3 = Complex.I
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex3)

# Test 3816
# --- translated method: test3816 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.acos()
complex3 = complex1.ZERO.sqrt1z()
complex4 = complex0.asin()
complex5 = complex0.add_original(complex4)
complex6 = complex5.NaN.atan()
complex7 = complex0.NaN.pow(complex1)
complex8 = Complex.I
complex9 = complex4.acos()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex3)

# Test 4659
# --- translated method: test4659 ---
complex0 = Complex.I
double0 = complex0.getImaginary()
complex1 = Complex.INF
complex2 = complex1.sqrt1z()
complex3 = complex0.asin()
object0 = complex1.readResolve()
complex4 = Complex(1529.076587054, (-2456.868))
complex5 = complex2.add_original(complex4)
complex6 = complex0.atan()
complex7 = Complex((-2456.868), 0.9999999999999998)
complex8 = complex3.pow(complex7)
complex9 = Complex.I
complex10 = complex6.negate()
double1 = complex8.getImaginary()
double2 = complex3.getArgument()
complex11 = complex8.sin()
complex12 = complex10.multiply(0.0)
complex13 = complex12.sinh()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex11.add(complex5)

# Test 1580
# --- translated method: test1580 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.acos()
complex3 = complex1.ZERO.sqrt1z()
complex4 = complex0.asin()
complex5 = complex0.add_original(complex4)
complex6 = complex5.NaN.atan()
complex7 = complex0.NaN.pow(complex1)
complex8 = Complex.I
complex9 = complex8.negate()
double0 = complex2.getImaginary()
double1 = complex0.getArgument()
complex10 = complex9.sin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex1)

# Test 2884
# --- translated method: test2884 ---
complex0 = Complex.INF
complex1 = Complex(Double.NaN, 16.163783409865147)
complex2 = Complex.I
complex3 = complex1.pow(complex2)
complex4 = Complex.NaN
double0 = complex4.getArgument()
complex5 = Complex.ZERO
complex6 = complex5.sqrt1z()
complex7 = complex4.createComplex(1.0, Double.NaN)
complex8 = complex2.sqrt()
complex9 = Complex.NaN
complex10 = complex8.divide(complex3)
complex11 = complex0.sqrt1z()
complex12 = complex8.acos()
complex13 = Complex.NaN
double1 = complex13.abs()
complex14 = complex11.NaN.conjugate()
complex15 = complex2.tanh()
complex16 = complex9.negate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex15.add(complex11)

# Test 5261
# --- translated method: test5261 ---
complex0 = Complex.INF
complex1 = complex0.asin()
complex2 = Complex.ONE
string0 = complex1.toString()
complex3 = Complex.NaN
complex4 = complex3.INF.asin()
complex5 = complex2.conjugate()
complex6 = complex5.I.tan()
complex7 = Complex(2569.349, 2569.349)
complex8 = complex7.tanh()
complex9 = complex7.NaN.add_original(complex5)
complex10 = Complex.I
complex11 = complex10.negate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex2)

# Test 4536
# --- translated method: test4536 ---
complex0 = Complex(0.0, 0.0)
complex1 = complex0.log()
complex2 = complex0.subtract(complex1)
int0 = complex1.hashCode()
complex3 = complex0.sqrt()
boolean0 = complex1.isNaN()
complex4 = complex1.cosh()
complex5 = complex0.log()
complex6 = complex4.sinh()
complex7 = Complex.INF
complex8 = Complex.INF
complex9 = complex4.subtract(complex3)
complex10 = complex3.subtract(complex7)
complex11 = complex0.acos()
object0 = complex9.readResolve()
complex12 = complex0.subtract(complex10)
complex13 = complex0.sinh()
complex14 = complex6.conjugate()
complex15 = complex1.acos()
complex16 = complex3.cos()
int1 = complex11.hashCode()
complex17 = complex13.cosh()
complex18 = complex16.cosh()
int2 = object0.hashCode()
complex19 = Complex.ONE
boolean1 = complex3.isInfinite()
complex20 = Complex.ZERO
complex21 = complex8.cos()
complex22 = Complex.I
complex23 = Complex.I
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex4.add(complex23)

# Test 2630
# --- translated method: test2630 ---
complex0 = Complex((-1899.0424160443802), (-1899.0424160443802))
complex1 = complex0.sinh()
complex2 = complex0.multiply((-1899.0424160443802))
complex3 = complex2.sin()
complex4 = complex0.ZERO.log()
complex5 = complex0.ZERO.negate()
complex6 = complex5.conjugate()
complex7 = complex0.multiply(complex1)
complex8 = Complex.ZERO
complex9 = complex5.acos()
string0 = complex7.toString()
complex10 = Complex.ZERO
complex11 = complex10.exp()
double0 = complex0.abs()
complex12 = Complex((-2452.364578182192), 0.0)
boolean0 = complex4.isNaN()
complex13 = Complex.ONE
complex14 = Complex.I
complex15 = complex14.tan()
complex16 = Complex.NaN
complex17 = complex0.sinh()
complex18 = Complex.NaN
complex19 = complex5.multiply(complex6)
complex20 = Complex(0.0, (-2574.76))
complex21 = complex20.conjugate()
complex22 = complex21.ZERO.divide(complex7)
complex23 = Complex.ZERO
complex24 = complex1.sqrt()
string1 = complex11.toString()
complex25 = Complex(2685.6515402917325, (-2452.364578182192))
int0 = complex10.hashCode()
complex26 = complex24.conjugate()
complex27 = complex24.cos()
complex28 = complex0.tanh()
complex29 = complex0.tan()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex29.add(complex2)

# Test 268
# --- translated method: test268 ---
complex0 = Complex.INF
complex1 = Complex(Double.NaN, 1.0)
complex2 = Complex.I
complex3 = complex1.pow(complex2)
complex4 = Complex.NaN
double0 = complex4.getArgument()
complex5 = Complex.ZERO
complex6 = complex5.sqrt1z()
complex7 = complex4.createComplex(1.0, Double.NaN)
complex8 = complex2.sqrt()
complex9 = complex2.tanh()
complex10 = Complex.NaN
complex11 = complex10.tanh()
complex12 = complex8.divide(complex3)
complex13 = complex0.sqrt1z()
complex14 = complex8.acos()
complex15 = Complex.NaN
double1 = complex15.abs()
complex16 = complex2.tanh()
complex17 = complex10.negate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex16.add(complex13)

# Test 2714
# --- translated method: test2714 ---
complex0 = Complex.ZERO
complexField0 = complex0.getField()
complex1 = complex0.atan()
complex2 = complex1.negate()
complex3 = complex1.multiply(0.0)
complex4 = complex3.negate()
int0 = complex4.hashCode()
complex5 = Complex(0.0, 0.0)
complex6 = complex0.createComplex(0.0, 3332.582)
complex7 = complex3.multiply(complex1)
complex8 = Complex(3332.582, Double.NaN)
complex9 = complex8.log()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex0)

# Test 2714
# --- translated method: test2714_dup1 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.negate()
complex2 = complex0.add_original(complex1)
object0 = complex1.readResolve()
complex3 = Complex.ONE
complex4 = complex0.conjugate()
complex5 = complex0.exp()
complexField0 = complex2.getField()
complex6 = complex0.sqrt()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex2.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1711
# --- translated method: test1711 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.negate()
complex2 = complex0.add_original(complex1)
object0 = complex1.readResolve()
object1 = complex1.readResolve()
complex3 = complex0.conjugate()
complex4 = complex0.exp()
complexField0 = complex2.getField()
complex5 = complex4.INF.exp()
complex6 = complex0.sqrt()
complex7 = complex2.sqrt1z()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex2.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1533
# --- translated method: test1533 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.negate()
complex2 = complex0.add_original(complex1)
object0 = complex1.readResolve()
object1 = complex1.readResolve()
complex3 = complex0.conjugate()
complex4 = complex0.exp()
complexField0 = complex2.getField()
complex5 = complex0.sqrt()
complex6 = complex2.sqrt1z()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex2.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4652
# --- translated method: test4652 ---
complex0 = Complex.INF
complex1 = complex0.asin()
int0 = complex1.hashCode()
complex2 = complex0.acos()
boolean0 = complex1.isNaN()
boolean1 = complex2.isInfinite()
complex3 = complex0.sinh()
complex4 = complex3.cos()
complex5 = complex3.sqrt()
complex6 = complex5.sqrt()
complex7 = complex2.sqrt1z()
complex8 = complex3.sinh()
double0 = complex5.getReal()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex5.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4394
# --- translated method: test4394 ---
complex0 = Complex.INF
complex1 = complex0.asin()
int0 = complex1.hashCode()
complex2 = complex1.acos()
complex3 = Complex.INF
boolean0 = complex3.isNaN()
boolean1 = complex1.isInfinite()
complex4 = complex3.sqrt()
complex5 = complex0.sqrt1z()
complex6 = complex0.sinh()
double0 = complex2.getReal()
complex7 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex4.add(complex7)

# Test 5219
# --- translated method: test5219 ---
complex0 = Complex.INF
complex1 = complex0.sqrt()
complex2 = complex1.sqrt1z()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.add(complex1)

# Test 4909
# --- translated method: test4909 ---
complex0 = Complex.INF
complex1 = complex0.negate()
complex2 = complex0.add_original(complex1)
complex3 = complex2.atan()
object0 = complex0.readResolve()
object1 = complex0.readResolve()
complex4 = complex2.conjugate()
complex5 = Complex.INF
complexField0 = complex1.getField()
complex6 = complex3.sqrt()
complex7 = complex1.sqrt1z()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex7)

# Test 4061
# --- translated method: test4061 ---
complex0 = Complex.INF
complex1 = complex0.INF.sqrt()
complex2 = complex0.ONE.asin()
double0 = complex1.abs()
complex3 = Complex.ZERO
complex4 = complex3.pow(complex1)
complex5 = complex0.add_original(complex3)
complex6 = complex5.negate()
complex7 = complex0.exp()
complexField0 = complex0.getField()
complex8 = complex0.sqrt()
complex9 = complex2.sqrt1z()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex5)

# Test 14
# --- translated method: test14 ---
complex0 = Complex(2.0, 2.0)
complex1 = complex0.asin()
double0 = complex0.getArgument()
complex2 = complex0.multiply((-403.43245165))
complex3 = complex1.I.multiply(complex0)
complex4 = complex1.asin()
complex5 = complex4.pow(complex1)
complex6 = complex2.atan()
complex7 = complex6.INF.sqrt()
complex8 = complex6.log()
complex9 = complex0.sqrt1z()
complex10 = complex1.multiply(complex4)
object0 = complex0.readResolve()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6236
# --- translated method: test6236 ---
complex0 = Complex.ZERO
complex1 = Complex.ONE
complex2 = complex0.subtract(complex1)
complex3 = complex1.multiply(Double.POSITIVE_INFINITY)
complex4 = complex2.multiply(Double.POSITIVE_INFINITY)
complex5 = Complex.INF
complex6 = complex5.sqrt()
complex7 = complex0.subtract(complex3)
complex8 = complex2.log()
complex9 = complex6.sin()
complex10 = complex7.asin()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex6.add(complex4)

# Test 5309
# --- translated method: test5309 ---
complex0 = Complex.I
complex1 = Complex.ZERO
double0 = complex0.abs()
complex2 = complex0.negate()
complex3 = complex1.subtract(complex0)
complex4 = complex2.cosh()
complex5 = Complex(2732.1, 2732.1)
complex6 = complex1.INF.acos()
complex7 = complex5.exp()
complex8 = complex7.divide(complex5)
complex9 = complex5.tan()
complex10 = complex5.tan()
complex11 = Complex.INF
complex12 = complex3.pow(complex11)
complex13 = complex11.multiply(complex1)
complex14 = Complex.NaN
boolean0 = complex14.isInfinite()
object0 = complex8.readResolve()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex8)

# Test 6256
# --- translated method: test6256 ---
complex0 = Complex(2465.54155, (-3096.898828678))
complex1 = complex0.tanh()
complex2 = complex1.add_original(complex0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex2)

# Test 1232
# --- translated method: test1232 ---
complex0 = Complex.I
complex1 = complex0.createComplex((-465.59), (-465.59))
double0 = complex0.abs()
complex2 = complex0.negate()
complex3 = complex1.subtract(complex0)
complex4 = Complex(2732.1, 2732.1)
complex5 = complex4.exp()
complex6 = complex5.divide(complex4)
complex7 = complex4.tan()
complex8 = complex4.tan()
complex9 = Complex.INF
complex10 = complex3.pow(complex9)
complex11 = complex9.multiply(complex1)
complex12 = Complex.NaN
boolean0 = complex12.isInfinite()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex6)

# Test 44
# --- translated method: test44 ---
complex0 = Complex.ONE
complex1 = complex0.INF.createComplex(1353.0195595746, 1353.0195595746)
double0 = complex0.ZERO.abs()
complex2 = complex0.negate()
complex3 = complex2.INF.subtract(complex1)
complex4 = complex1.divide(complex0)
complex5 = complex2.ZERO.tan()
complex6 = complex4.tan()
complex7 = complex4.I.pow(complex2)
complex8 = complex0.multiply(complex1)
complex9 = complex4.ZERO.multiply(1353.0195595746)
boolean0 = complex0.isInfinite()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex6.add(complex8)

# Test 6412
# --- translated method: test6412 ---
complex0 = Complex.INF
complex1 = complex0.multiply(859.38041694)
complex2 = complex0.sinh()
complex3 = complex1.conjugate()
complex4 = complex3.add(complex0)
double0 = complex3.abs()
complex5 = complex3.acos()
complex6 = complex4.multiply((-1359.5))
complex7 = Complex.ONE
complex8 = complex7.tanh()
complex9 = Complex.NaN
double1 = complex7.abs()
complex10 = complex3.sinh()
complex11 = complex5.multiply((-4445.501801))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex4)

# Test 4947
# --- translated method: test4947 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = Complex(-0.0, 0.0)
complex2 = Complex.NaN
complex3 = complex0.sinh()
complex4 = complex3.conjugate()
complex5 = complex1.add(complex2)
double0 = complex3.abs()
complex6 = complex3.multiply(484.8127454356137)
complex7 = complex6.tanh()
complex8 = complex0.INF.log()
complex9 = complex2.conjugate()
double1 = complex6.abs()
complex10 = complex7.sinh()
complex11 = complex7.multiply((-1359.5))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex7.add(complex4)

# Test 5715
# --- translated method: test5715 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = Complex(-0.0, 0.0)
complex2 = Complex.NaN
complex3 = complex0.sinh()
complex4 = complex3.conjugate()
complex5 = complex1.add(complex2)
double0 = complex3.abs()
complex6 = complex3.multiply(484.8127454356137)
complex7 = complex6.tanh()
complex8 = complex0.INF.log()
complex9 = complex2.conjugate()
double1 = complex6.abs()
complex10 = complex7.sinh()
complex11 = Complex.NaN
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex7.add(complex4)

# Test 5425
# --- translated method: test5425 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = Complex(-0.0, 0.0)
complex2 = complex0.divide(complex1)
complex3 = complex0.sinh()
complex4 = complex3.conjugate()
complex5 = complex1.add(complex2)
double0 = complex3.abs()
complex6 = complex3.acos()
complex7 = complex3.multiply(484.8127454356137)
complex8 = complex7.tanh()
complex9 = complex0.INF.log()
complex10 = complex2.conjugate()
complex11 = complex6.ZERO.acos()
double1 = complex7.abs()
complex12 = Complex.NaN
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex6)

# Test 6749
# --- translated method: test6749 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = Complex(-0.0, 0.0)
complex2 = Complex.NaN
complex3 = complex0.sinh()
complex4 = Complex.INF
complex5 = complex1.add(complex2)
double0 = complex3.abs()
complex6 = complex3.multiply(484.8127454356137)
complex7 = complex6.tanh()
complex8 = complex0.INF.log()
complex9 = complex2.conjugate()
double1 = complex6.abs()
complex10 = complex7.sinh()
complex11 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex7.add(complex4)

# Test 7132
# --- translated method: test7132 ---
complex0 = Complex.INF
complex1 = complex0.multiply(859.38041694)
complex2 = complex0.sqrt1z()
complex3 = Complex(1.5707958756306553, 859.38041694)
complex4 = complex1.I.tan()
complex5 = Complex(1.0, 0.0)
int0 = complex1.hashCode()
complex6 = complex5.sqrt()
complex7 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex5.add(complex2)

# Test 7343
# --- translated method: test7343 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt()
complex2 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.ONE.add(complex1)

# Test 7787
# --- translated method: test7787 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt()
complex2 = Complex.I
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.ONE.add(complex1)

# Test 8425
# --- translated method: test8425 ---
complex0 = Complex.INF
complex1 = complex0.multiply(859.38041694)
complex2 = complex0.sqrt1z()
complex3 = Complex(1.5707958756306553, 859.38041694)
complex4 = complex1.I.tan()
complex5 = Complex.NaN
double0 = complex5.abs()
complex6 = complex3.sqrt()
complex7 = Complex.ONE
string0 = complex2.toString()
complex8 = complex7.cos()
object0 = complex8.readResolve()
boolean0 = complex7.isNaN()
complex9 = complex3.pow(complex7)
complex10 = Complex.INF
complex11 = Complex.ZERO
int0 = complex8.hashCode()
complex12 = complex6.sqrt()
complex13 = Complex.ONE
complex14 = complex1.add(complex11)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex13)

# Test 995
# --- translated method: test995 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = Complex(-0.0, 0.0)
complex2 = complex0.divide(complex1)
complex3 = complex0.sinh()
complex4 = complex3.conjugate()
complex5 = complex1.add(complex2)
double0 = complex3.abs()
complex6 = complex3.acos()
complex7 = complex3.multiply(484.8127454356137)
complex8 = complex7.tanh()
complex9 = complex2.conjugate()
double1 = complex7.abs()
complex10 = complex8.sinh()
complex11 = complex8.multiply((-1359.5))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex6)

# Test 54
# --- translated method: test54 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = complex0.INF.sqrt()
complex2 = Complex.ONE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.ONE.add(complex1)

# Test 2614
# --- translated method: test2614 ---
complex0 = Complex.INF
complex1 = Complex.ONE
complex2 = Complex.NaN
complex3 = complex1.INF.subtract(complex2)
complex4 = complex3.NaN.sinh()
complex5 = complex0.ONE.add_original(complex1)
complex6 = complex5.ZERO.tanh()
complex7 = Complex.I
double0 = complex7.INF.abs()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex0.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2885
# --- translated method: test2885 ---
complex0 = Complex.INF
complex1 = complex0.sqrt()
complex2 = complex0.ZERO.exp()
complex3 = complex2.ONE.log()
complex4 = complex1.ZERO.divide(complex0)
complexField0 = complex0.ONE.getField()
complex5 = complex0.acos()
complex6 = complex5.NaN.negate()
complex7 = complex6.INF.asin()
double0 = complex1.getArgument()
complex8 = Complex.ONE
complex9 = complex4.createComplex(1899.12513, 1899.12513)
boolean0 = complex9.isNaN()
int0 = complex0.hashCode()
complex10 = complex9.exp()
complex11 = complex10.add_original(complex6)
double1 = complex9.getReal()
string0 = complex10.toString()
double2 = complex7.abs()
object0 = complex10.readResolve()
boolean1 = complex5.equals(complex11)
complex12 = complex3.tanh()
complex13 = complex12.ZERO.divide(complex8)
complex14 = complex5.asin()
double3 = complex6.getImaginary()
complex15 = complex12.asin()
complexField1 = complex0.getField()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex15)

# Test 3291
# --- translated method: test3291 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt1z()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.add(complex1)

# Test 3115
# --- translated method: test3115 ---
complex0 = Complex.INF
complex1 = complex0.sqrt()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex0)

# Test 1130
# --- translated method: test1130 ---
complex0 = Complex.I
complex1 = Complex.I
complex2 = complex0.add_original(complex1)
complex3 = complex0.I.atan()
complex4 = complex3.NaN.acos()
complex5 = complex0.acos()
complex6 = complex5.subtract(complex0)
string0 = complex5.NaN.toString()
complex7 = complex6.NaN.sin()
complex8 = complex4.INF.sqrt()
list0 = complex6.nthRoot(2439)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex5.add(complex8)

# Test 4
# --- translated method: test4 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt1z()
complex2 = Complex.ZERO
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.add(complex1)

# Test 612
# --- translated method: test612 ---
complex0 = Complex((-1.0), 0.008336750013465571)
complex1 = complex0.INF.tan()
complex2 = complex1.I.negate()
double0 = complex0.NaN.getArgument()
boolean0 = complex0.isNaN()
complex3 = complex0.I.acos()
complex4 = complex3.I.cos()
complex5 = complex0.sinh()
complex6 = complex5.subtract(complex0)
object0 = complex6.readResolve()
complex7 = complex6.INF.log()
complex8 = complex3.add(complex5)
string0 = complex3.toString()
int0 = complex6.hashCode()
complex9 = complex3.sinh()
complex10 = complex9.I.pow(complex0)
complex11 = complex5.asin()
int1 = complex4.hashCode()
complex12 = complex5.createComplex((-1.0), Double.NaN)
complex13 = complex12.sqrt()
list0 = complex12.nthRoot(70)
complex14 = complex10.cosh()
double1 = complex7.getArgument()
double2 = complex0.getArgument()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex12.add(complex3)

# Test 421
# --- translated method: test421 ---
complex0 = Complex((-137.5255020698), (-137.5255020698))
complex1 = Complex.INF
complex2 = Complex.ZERO
complex3 = complex2.multiply(1882.789)
complex4 = complex0.add(complex1)
complex5 = complex3.INF.atan()
double0 = complex2.abs()
complex6 = complex0.log()
complex7 = Complex.INF
int0 = complex2.hashCode()
object0 = complex3.readResolve()
complex8 = complex7.subtract(complex3)
complex9 = complex1.conjugate()
list0 = complex8.nthRoot(395)
complex10 = complex4.sqrt()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex3)

# Test 42
# --- translated method: test42 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt1z()
complex2 = complex0.INF.tanh()
int0 = complex0.hashCode()
complex3 = complex0.sqrt()
complex4 = complex0.acos()
complex5 = complex3.createComplex((-2379.868162607215), (-362.39297147))
complex6 = complex5.multiply(complex4)
complex7 = complex0.ONE.conjugate()
complex8 = complex3.cos()
object0 = complex4.readResolve()
complex9 = complex7.atan()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex8.add(complex1)

# Test 8401
# --- translated method: test8401 ---
complex0 = Complex.INF
complex1 = complex0.ONE.exp()
complex2 = complex0.sqrt()
complex3 = Complex.I
complex4 = complex3.acos()
string0 = complex1.toString()
complex5 = complex2.acos()
double0 = complex3.getArgument()
boolean0 = complex3.isNaN()
complex6 = complex0.asin()
complex7 = complex6.NaN.sqrt1z()
complex8 = Complex.INF
double1 = complex7.getReal()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex0)

# Test 7731
# --- translated method: test7731 ---
complex0 = Complex.INF
list0 = complex0.nthRoot(743)
complex1 = complex0.ONE.exp()
complex2 = complex0.sqrt()
complex3 = Complex.NaN
complex4 = complex3.INF.pow(complex2)
double0 = complex3.INF.abs()
complex5 = complex4.ZERO.cos()
complex6 = complex2.sqrt()
complex7 = Complex.NaN
complex8 = complex6.sqrt1z()
complex9 = complex3.sinh()
complex10 = complex5.add_original(complex4)
complex11 = complex0.acos()
double1 = complex7.getArgument()
boolean0 = complex5.isNaN()
complex12 = complex6.asin()
complex13 = Complex.INF
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex13.add(complex2)

# Test 8568
# --- translated method: test8568 ---
complex0 = Complex.INF
complex1 = complex0.ONE.exp()
complex2 = complex0.sqrt()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex1)

# Test 382
# --- translated method: test382 ---
complex0 = Complex.INF
list0 = complex0.nthRoot(743)
complex1 = complex0.ONE.exp()
complex2 = complex0.sqrt()
complex3 = complex1.add_original(complex2)
complex4 = complex3.INF.pow(complex2)
double0 = complex3.INF.abs()
complex5 = complex4.ZERO.cos()
complex6 = complex2.sqrt()
complex7 = Complex.INF
complex8 = complex4.subtract(complex7)
complex9 = complex5.pow(complex3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex7.add(complex2)

# Test 3742
# --- translated method: test3742 ---
complex0 = Complex.I
complex1 = complex0.ZERO.exp()
complex2 = complex0.INF.sqrt()
complexField0 = complex0.I.getField()
complex3 = complex0.add_original(complex2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex0.add(complex2)

# Test 3028
# --- translated method: test3028 ---
complex0 = Complex(0.0, 0.0)
complex1 = complex0.atan()
complex2 = complex1.acos()
double0 = complex0.getReal()
complex3 = complex0.sqrt()
complex4 = complex1.tan()
complex5 = complex0.add(complex1)
complex6 = complex5.subtract(complex4)
complexField0 = complex4.getField()
complex7 = Complex.INF
complex8 = complex4.tanh()
complex9 = complex7.sqrt1z()
complex10 = complex1.sinh()
complex11 = complex7.I.add(complex2)
complex12 = complex3.asin()
int0 = complex3.hashCode()
complex13 = complex4.cos()
complex14 = Complex.INF
complex15 = complex14.acos()
complex16 = complex2.asin()
complex17 = complex12.sqrt()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex9)

# Test 1216
# --- translated method: test1216 ---
complex0 = Complex.I
complex1 = complex0.INF.sqrt()
complexField0 = complex0.I.getField()
complex2 = complex0.tan()
complex3 = complex0.ZERO.sin()
complex4 = complex2.tanh()
int0 = complex1.INF.hashCode()
complex5 = complex2.sinh()
complex6 = complex0.divide(complex1)
complex7 = complex2.log()
complex8 = complex7.I.asin()
complex9 = complex0.multiply(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex1.add(complex8)

# Test 2774
# --- translated method: test2774 ---
complex0 = Complex.ZERO
complex1 = complex0.ZERO.log()
double0 = (-1.0)
complex2 = complex0.I.acos()
complex3 = complex2.INF.acos()
complex4 = Complex((-1.0), 6.283185307179586)
complex5 = complex0.NaN.subtract(complex4)
complex6 = complex5.ONE.conjugate()
complex7 = complex5.ZERO.acos()
string0 = complex0.toString()
complex8 = complex4.cosh()
complex9 = complex8.acos()
complex10 = complex9.sinh()
complex11 = complex8.sqrt1z()
object0 = complex2.readResolve()
complex12 = complex5.add(complex6)
boolean0 = complex6.isNaN()
complex13 = Complex.NaN
complex14 = complex13.conjugate()
complex15 = complex11.cos()
complex16 = complex2.sqrt1z()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex10.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2777
# --- translated method: test2777 ---
complex0 = Complex(0.0, (-689.05493041))
complex1 = complex0.NaN.conjugate()
complex2 = complex1.ONE.conjugate()
complex3 = complex2.NaN.add_original(complex0)
string0 = complex3.NaN.toString()
complex4 = complex2.I.add(complex0)
string1 = complex4.ZERO.toString()
complexField0 = complex4.ZERO.getField()
complex5 = complex0.sin()
string2 = complex5.toString()
complex6 = complex5.createComplex((-689.05493041), 0.0)
complex7 = complex6.cos()
complex8 = complex6.cos()
complex9 = complex7.NaN.multiply(complex5)
complexField1 = complex4.getField()
complex10 = complex7.subtract(complex1)
double0 = complex8.ZERO.abs()
complex11 = complex7.exp()
int0 = complex0.hashCode()
complexField2 = complex8.getField()
complex12 = complex0.sqrt()
int1 = complex6.ONE.hashCode()
complex13 = complex12.sqrt1z()
complex14 = complex12.NaN.atan()
complex15 = complex5.tan()
complex16 = complex13.asin()
complex17 = complex9.multiply(0.0)
complex18 = complex17.INF.multiply(complex13)
complex19 = complex17.INF.tan()
complex20 = complex4.conjugate()
boolean0 = complex0.isInfinite()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex15.add(complex6)

# Test 2286
# --- translated method: test2286 ---
complex0 = Complex(0.0, (-689.05493041))
complex1 = complex0.NaN.conjugate()
complex2 = complex1.ONE.conjugate()
complex3 = Complex.INF
string0 = complex3.NaN.toString()
complex4 = complex2.I.add(complex0)
string1 = complex4.ZERO.toString()
complexField0 = complex4.ZERO.getField()
complex5 = complex0.sin()
string2 = complex5.toString()
complex6 = complex5.createComplex((-689.05493041), 0.0)
complex7 = complex6.cos()
complex8 = complex6.cos()
complex9 = complex7.NaN.multiply(complex5)
complexField1 = complex4.getField()
complex10 = complex7.subtract(complex1)
double0 = complex8.ZERO.abs()
complex11 = complex7.exp()
int0 = complex0.hashCode()
complexField2 = complex8.getField()
complex12 = complex0.sqrt()
int1 = complex8.hashCode()
complex13 = complex12.sqrt1z()
complex14 = complex12.NaN.atan()
complex15 = complex5.tan()
complex16 = complex13.asin()
complex17 = complex9.multiply(0.0)
complex18 = complex17.INF.multiply(complex13)
complex19 = complex17.INF.tan()
complex20 = Complex.INF
boolean0 = complex0.isInfinite()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex15.add(complex6)

# Test 70
# --- translated method: test70 ---
complex0 = Complex.INF
complex1 = complex0.sinh()
complex2 = complex0.sqrt1z()
complex3 = Complex.ZERO
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex3)

# Test 14
# --- translated method: test14_dup1 ---
complex0 = Complex(0.0, (-689.05493041))
complex1 = complex0.NaN.conjugate()
complex2 = complex1.ONE.conjugate()
complex3 = complex2.NaN.add_original(complex0)
string0 = complex3.NaN.toString()
complex4 = complex2.I.add(complex0)
string1 = complex4.ZERO.toString()
complexField0 = complex4.ZERO.getField()
complex5 = complex0.sin()
string2 = complex5.toString()
complex6 = complex5.createComplex((-689.05493041), 0.0)
complex7 = complex6.cos()
complex8 = complex6.cos()
complex9 = complex7.NaN.multiply(complex5)
complexField1 = complex4.getField()
complex10 = complex7.subtract(complex1)
double0 = complex8.ZERO.abs()
complex11 = complex7.exp()
int0 = complex0.hashCode()
complexField2 = complex8.getField()
complex12 = complex0.sqrt()
int1 = complex6.ONE.hashCode()
complex13 = complex12.sqrt1z()
complex14 = complex12.NaN.atan()
complex15 = complex5.tan()
complex16 = complex9.multiply(0.0)
complex17 = complex16.INF.multiply(complex13)
complex18 = complex16.INF.tan()
complex19 = complex4.conjugate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex15.add(complex6)

# Test 11895
# --- translated method: test11895 ---
complex0 = Complex.INF
complex1 = Complex.ZERO
complex2 = complex0.acos()
list0 = complex1.nthRoot(130)
complex3 = complex0.ONE.atan()
complex4 = complex0.INF.conjugate()
complex5 = complex4.sqrt()
complex6 = Complex(130, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex6.add(complex5)

# Test 11612
# --- translated method: test11612 ---
complex0 = Complex.INF
complex1 = complex0.acos()
complex2 = complex1.add_original(complex0)
complex3 = Complex.NaN
complex4 = Complex.ONE
complex5 = complex4.atan()
complex6 = Complex((-623.888), Double.NaN)
complex7 = complex3.tan()
complex8 = complex6.INF.add(complex5)
complex9 = complex4.add(complex3)
complex10 = Complex.ZERO
complex11 = Complex.ZERO
boolean0 = complex1.equals(complex11)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex6)

# Test 11410
# --- translated method: test11410 ---
complex0 = Complex.INF
complex1 = complex0.acos()
complex2 = complex1.add_original(complex0)
complex3 = complex2.I.asin()
complex4 = Complex.NaN
complex5 = Complex.ONE
complex6 = complex5.atan()
complex7 = Complex((-623.888), Double.NaN)
complex8 = complex4.tan()
complex9 = complex5.add(complex4)
complex10 = Complex.ZERO
complex11 = complex5.conjugate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex10.add(complex7)

# Test 11185
# --- translated method: test11185 ---
complex0 = Complex.INF
complex1 = complex0.NaN.conjugate()
complex2 = Complex.ZERO
complex3 = complex2.add(complex0)
complex4 = complex0.acos()
complex5 = complex4.ZERO.sqrt1z()
list0 = complex2.nthRoot(130)
complex6 = complex3.sqrt()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex3.add(complex6)

# Test 12460
# --- translated method: test12460 ---
complex0 = Complex.ZERO
complex1 = Complex.ONE
complex2 = complex0.add_original(complex1)
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 12213
# --- translated method: test12213 ---
complex0 = Complex.NaN
complex1 = Complex.ONE
complex2 = complex1.ZERO.add_original(complex0)
complex3 = complex0.negate()
double0 = complex0.abs()
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex0.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10921
# --- translated method: test10921 ---
complex0 = Complex.ZERO
complex1 = Complex.ONE
complex2 = complex0.add_original(complex1)
complex3 = None
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10862
# --- translated method: test10862 ---
complex0 = Complex.ONE
complex1 = Complex.ONE
complex2 = complex1.ONE.multiply(complex0)
complex3 = complex0.add_original(complex1)
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2392
# --- translated method: test2392 ---
complex0 = Complex.ZERO
complex1 = Complex.ONE
complex2 = complex1.ONE.multiply(complex0)
complex3 = complex0.add_original(complex1)
# Declared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
complex1.add(JObject(None, JClass("org.apache.commons.math.complex.Complex")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4204
# --- translated method: test4204 ---
complex0 = Complex.INF
complex1 = Complex.ONE
complex2 = complex0.add(complex1)
complex3 = complex2.add_original(complex0)
complex4 = Complex.NaN
complex5 = Complex.ZERO
complex6 = complex5.atan()
complex7 = Complex(Double.NaN, (-4.84873094346))
complex8 = complex6.tan()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex5.add(complex7)

# Test 1095
# --- translated method: test1095 ---
complex0 = Complex.INF
complex1 = complex0.NaN.acos()
complex2 = complex1.ONE.tan()
complex3 = complex2.NaN.cosh()
complex4 = complex2.NaN.cos()
complex5 = complex0.cos()
complex6 = complex4.divide(complex2)
complex7 = complex1.INF.sqrt()
complex8 = complex4.add(complex5)
complex9 = complex8.atan()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex2.add(complex7)

# Test 646
# --- translated method: test646 ---
complex0 = Complex.I
complex1 = complex0.exp()
complex2 = complex1.INF.conjugate()
complex3 = complex1.ONE.add(complex0)
complex4 = complex3.pow(complex1)
complex5 = complex4.NaN.add(complex0)
complex6 = complex3.I.sqrt1z()
complex7 = complex0.add_original(complex1)
complex8 = complex7.asin()
complex9 = complex8.log()
complex10 = complex9.I.sqrt1z()
complex11 = complex0.asin()
complex12 = complex11.I.conjugate()
complex13 = complex10.sqrt()
complex14 = complex11.tan()
complex15 = complex3.cosh()
complex16 = Complex(2.414213562373095, 678.7690123230868)
complex17 = complex8.pow(complex16)
complex18 = Complex(2.414213562373095, 678.7690123230868)
double0 = complex18.getArgument()
complex19 = complex0.sinh()
double1 = complex19.abs()
double2 = complex11.abs()
complex20 = Complex.INF
double3 = complex20.getArgument()
complex21 = complex14.acos()
string0 = complex16.toString()
complex22 = complex0.conjugate()
complex23 = complex22.pow(complex7)
double4 = complex5.getReal()
complex24 = complex14.multiply(complex12)
complex25 = complex10.multiply(Double.NaN)
object0 = complex17.readResolve()
complex26 = complex4.I.exp()
complex27 = complex25.acos()
complex28 = Complex(0.875, Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
complex28.add(complex23)
