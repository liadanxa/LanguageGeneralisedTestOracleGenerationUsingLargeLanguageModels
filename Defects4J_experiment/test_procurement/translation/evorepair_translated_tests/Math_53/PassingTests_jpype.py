# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_53\PassingTests.java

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

# Test 7250
# --- translated method: test7250 ---
complex0 = Complex.INF
complex1 = complex0.add(complex0)
complex2 = complex1.add(complex0)

# Test 2
# --- translated method: test2 ---
complex0 = Complex((-620.2), 0.0)
complex1 = complex0.ZERO.negate()
complexField0 = complex1.ZERO.getField()
complex2 = complex0.INF.tanh()
complex3 = complex0.cos()
complex4 = complex0.I.negate()
complex5 = complex4.INF.subtract(complex3)
complex6 = complex4.I.sqrt()
complex7 = complex6.I.multiply(0.0)
complex8 = complex7.ONE.divide(complex2)
string0 = complex2.INF.toString()
complex9 = Complex.ONE
complex10 = complex9.NaN.multiply(complex2)
complex11 = complex3.add(complex9)

# Test 9081
# --- translated method: test9081 ---
complex0 = Complex.INF
string0 = complex0.toString()
complex1 = complex0.conjugate()
complex2 = complex0.tan()
complex3 = complex0.cosh()
complex4 = Complex.INF
complex5 = complex4.add(complex0)

# Test 8
# --- translated method: test8 ---
complex0 = Complex(6.283185307179586, 6.283185307179586)
complex1 = complex0.negate()
complex2 = complex1.INF.exp()
complex3 = complex1.NaN.multiply(6.283185307179586)
int0 = complex1.hashCode()
complex4 = complex1.atan()
complex5 = complex4.I.pow(complex1)
complex6 = complex2.acos()
double0 = complex4.NaN.abs()
complex7 = complex2.add_original(complex3)
string0 = complex7.INF.toString()
complex8 = complex4.tanh()
complex9 = complex8.ONE.sqrt1z()
double1 = complex8.ZERO.getArgument()
complex10 = complex2.log()
double2 = complex10.getReal()
object0 = complex6.readResolve()
complex11 = complex7.multiply(complex10)
complex12 = complex0.ONE.sqrt()
complex13 = complex3.ZERO.cos()
complex14 = complex11.createComplex(0.0, 0.0)
complex15 = complex14.ZERO.negate()
complexField0 = complex7.getField()
complex16 = complex6.add(complex1)

# Test 330
# --- translated method: test330 ---
complex0 = Complex.ONE
complex1 = Complex.ONE
string0 = complex1.toString()
complex2 = complex1.add_original(complex0)
complex3 = complex0.add(complex2)

# Test 2
# --- translated method: test2_dup1 ---
complex0 = Complex.ZERO
string0 = complex0.toString()
complex1 = complex0.sin()
int0 = complex0.hashCode()
complex2 = complex0.acos()
object0 = complex1.readResolve()
complex3 = complex2.atan()
complex4 = complex3.asin()
string1 = complex4.NaN.toString()
complex5 = complex4.add_original(complex3)
complex6 = complex0.add(complex5)

# Test 34
# --- translated method: test34 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.sin()
complex2 = complex1.ONE.negate()
double0 = (-487.87737352942)
complex3 = Complex((-3176.621679995), (-487.87737352942))
complex4 = complex0.INF.add(complex3)

# Test 20
# --- translated method: test20 ---
complex0 = Complex(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
complex1 = complex0.NaN.sin()
complex2 = complex0.ONE.tan()
complex3 = complex2.I.acos()
double0 = complex0.ONE.abs()
string0 = complex0.toString()
complex4 = complex0.NaN.add(complex3)

# Test 12
# --- translated method: test12 ---
complex0 = Complex.I
double0 = complex0.abs()
complex1 = complex0.I.createComplex(0.07692307692307693, 0.07692307692307693)
complex2 = Complex.NaN
complex3 = complex2.sin()
complex4 = complex0.divide(complex2)
complex5 = complex4.NaN.negate()
complex6 = complex0.add(complex4)

# Test 190
# --- translated method: test190 ---
complex0 = Complex.ZERO
complex1 = complex0.sqrt1z()
complex2 = complex1.ZERO.add_original(complex0)
complex3 = complex2.INF.conjugate()
double0 = complex3.ZERO.getArgument()
complex4 = complex3.ONE.cosh()
double1 = complex2.ZERO.abs()
double2 = complex1.I.abs()
complex5 = complex1.ONE.negate()
complex6 = complex5.I.atan()
complex7 = complex6.negate()
int0 = complex5.NaN.hashCode()
complex8 = complex0.conjugate()
complex9 = complex2.add(complex5)

# Test 18
# --- translated method: test18 ---
complex0 = Complex(Double.NaN, 0.0)
complex1 = Complex((-2768.4629827030726), Double.NaN)
complex2 = complex0.INF.sinh()
complex3 = complex2.NaN.log()
complex4 = Complex.INF
complex5 = complex2.NaN.cos()
complex6 = complex2.I.divide(complex4)
complex7 = complex6.divide(complex0)
complex8 = complex0.INF.negate()
complex9 = complex0.add_original(complex1)
complex10 = complex9.I.tanh()
complex11 = complex0.add(complex9)

# Test 6
# --- translated method: test6_dup1 ---
complex0 = Complex.ZERO
complex1 = complex0.ONE.acos()
complex2 = complex0.sinh()
complex3 = complex2.INF.multiply(0.0)
complex4 = complex1.ONE.acos()
complex5 = complex0.add(complex2)

# Test 52
# --- translated method: test52 ---
complex0 = Complex.I
complex1 = Complex.ZERO
complex2 = complex0.tan()
double0 = complex0.NaN.abs()
complex3 = complex0.NaN.add(complex1)
complex4 = Complex.ZERO
complex5 = complex3.INF.subtract(complex4)
string0 = complex5.ZERO.toString()
object0 = complex3.ZERO.readResolve()
complex6 = complex3.add_original(complex1)
complex7 = complex0.asin()
double1 = complex7.abs()
list0 = complex0.nthRoot(1)
complex8 = complex0.ZERO.cosh()
complex9 = complex0.add(complex6)

# Test 2929
# --- translated method: test2929 ---
complex0 = Complex.INF
complex1 = Complex.INF
complex2 = complex1.INF.tan()
complex3 = complex2.log()
object0 = complex1.I.readResolve()
complex4 = complex1.ZERO.createComplex(1.0, (-3285.403053))
complex5 = complex0.add_original(complex1)
complex6 = complex5.ONE.createComplex((-927.0), (-3285.403053))
complex7 = complex6.I.tanh()
complex8 = complex7.sin()
double0 = complex1.getReal()
complex9 = complex5.add(complex1)

# Test 1474
# --- translated method: test1474 ---
complex0 = Complex.ONE
complex1 = complex0.sinh()
boolean0 = complex1.isNaN()
double0 = complex0.getArgument()
complex2 = complex1.add(complex0)

# Test 16
# --- translated method: test16 ---
complex0 = Complex.INF
complex1 = complex0.INF.tanh()
complex2 = complex1.ZERO.tanh()
double0 = complex0.INF.abs()
complex3 = complex0.INF.pow(complex1)
object0 = complex1.readResolve()
complex4 = complex3.I.conjugate()
complex5 = Complex.ZERO
complex6 = Complex.I
complex7 = complex5.ZERO.add(complex6)

# Test 2
# --- translated method: test2_dup2 ---
complex0 = Complex((-1.0), (-1.0))
complex1 = complex0.ZERO.sqrt1z()
complex2 = complex0.ONE.cos()
complex3 = complex2.add_original(complex0)
complex4 = complex1.INF.sqrt()
complex5 = complex0.INF.sin()
double0 = complex0.getReal()
int0 = complex0.hashCode()
complex6 = complex0.INF.sqrt()
complexField0 = complex5.INF.getField()
complex7 = complex6.ZERO.cosh()
complex8 = complex7.ZERO.tanh()
complex9 = complex6.NaN.add(complex0)

# Test 2280
# --- translated method: test2280 ---
complex0 = Complex.ZERO
complex1 = complex0.ZERO.log()
complex2 = complex0.I.acos()
complex3 = complex2.INF.acos()
complex4 = Complex((-1.0), 3259.0902)
complex5 = complex0.NaN.subtract(complex4)
complex6 = complex1.add(complex0)
complex7 = Complex.I
complex8 = complex6.add(complex1)

# Test 11265
# --- translated method: test11265 ---
complex0 = Complex.INF
complex1 = Complex.ONE
complex2 = Complex.INF
complex3 = complex0.add_original(complex1)
complex4 = complex3.cos()
complex5 = Complex.INF
complex6 = complex5.add(complex0)
complex7 = complex6.add_original(complex0)
complex8 = complex6.sinh()
int0 = complex1.hashCode()
boolean0 = complex7.isNaN()
complex9 = complex1.NaN.tan()
complex10 = complex5.atan()
complex11 = complex2.add(complex5)

# Test 2021
# --- translated method: test2021 ---
complex0 = Complex.ZERO
complex1 = Complex.ZERO
complex2 = complex0.pow(complex1)
object0 = complex0.NaN.readResolve()
complex3 = complex0.log()
list0 = complex3.INF.nthRoot(1)
complex4 = complex1.I.exp()
complex5 = complex4.NaN.cosh()
complex6 = complex3.NaN.conjugate()
complex7 = complex0.ONE.tan()
complex8 = complex0.negate()
complex9 = complex8.I.divide(complex6)
complex10 = complex8.I.createComplex((-488.4), (-488.4))
double0 = complex1.INF.abs()
boolean0 = complex8.isNaN()
complex11 = complex3.log()
complex12 = complex1.sqrt()
complex13 = complex12.ZERO.exp()
complex14 = complex12.ZERO.sinh()
double1 = complex8.abs()
complex15 = complex3.sqrt()
complex16 = complex15.ZERO.exp()
complex17 = complex6.atan()
complex18 = complex17.tanh()
complex19 = Complex.ONE
complex20 = complex12.divide(complex19)
int0 = complex8.hashCode()
double2 = complex12.ZERO.getArgument()
complex21 = complex10.add(complex6)

# Test 1624
# --- translated method: test1624 ---
complex0 = Complex.ZERO
complex1 = Complex.ZERO
complex2 = complex0.pow(complex1)
object0 = complex0.NaN.readResolve()
complex3 = complex0.log()
list0 = complex3.INF.nthRoot(1)
complex4 = complex1.I.exp()
complex5 = Complex.ZERO
complex6 = complex3.NaN.conjugate()
complex7 = complex0.ONE.tan()
complex8 = complex0.negate()
complex9 = complex8.I.divide(complex6)
complex10 = complex8.I.createComplex((-488.4), (-488.4))
boolean0 = complex8.isNaN()
complex11 = complex3.log()
complex12 = complex1.sqrt()
complex13 = complex12.ZERO.exp()
complex14 = complex13.ZERO.conjugate()
complex15 = complex12.ZERO.sinh()
double0 = complex8.abs()
complex16 = complex3.sqrt()
complex17 = complex16.ZERO.exp()
complex18 = complex6.atan()
complex19 = complex18.tanh()
complex20 = Complex.ONE
complex21 = complex12.divide(complex20)
int0 = complex8.hashCode()
double1 = complex12.ZERO.getArgument()
complex22 = complex10.add(complex6)

# Test 1447
# --- translated method: test1447 ---
complex0 = Complex.ZERO
complex1 = Complex.ZERO
complex2 = complex0.pow(complex1)
object0 = complex0.NaN.readResolve()
complex3 = complex0.log()
list0 = complex3.INF.nthRoot(1)
complex4 = complex1.I.exp()
complex5 = complex4.NaN.cosh()
complex6 = complex5.I.cosh()
complex7 = complex3.NaN.conjugate()
complex8 = complex0.ONE.tan()
complex9 = complex0.negate()
complex10 = complex9.I.divide(complex7)
complex11 = complex9.I.createComplex((-488.4), (-488.4))
double0 = complex1.INF.abs()
boolean0 = complex9.isNaN()
complex12 = complex3.log()
complex13 = complex1.sqrt()
complex14 = complex13.ZERO.exp()
complex15 = complex13.ZERO.sinh()
double1 = complex9.abs()
complex16 = complex3.sqrt()
complex17 = complex16.ZERO.exp()
complex18 = complex7.atan()
complex19 = complex18.tanh()
complex20 = Complex.ONE
complex21 = complex13.divide(complex20)
int0 = complex9.hashCode()
double2 = complex13.ZERO.getArgument()
complex22 = complex11.add(complex7)

# Test 1616
# --- translated method: test1616 ---
complex0 = Complex.I
double0 = complex0.ZERO.getArgument()
boolean0 = complex0.isNaN()
string0 = complex0.toString()
complex1 = Complex.ZERO
complex2 = complex0.subtract(complex1)
complexField0 = complex0.getField()
complex3 = complex2.sin()
complex4 = complex0.multiply(2.0)
complex5 = complex2.add(complex0)
complex6 = Complex(2.0, 0.0)
complex7 = complex6.atan()
complex8 = complex0.subtract(complex6)
complex9 = complex5.acos()
double1 = complex7.abs()
complex10 = complex6.add_original(complex1)
complex11 = Complex.INF
complex12 = complex2.multiply(2.0)
complex13 = Complex.ONE
complex14 = complex4.conjugate()
complexField1 = complex6.getField()
complex15 = complex6.sinh()
complex16 = complex0.sinh()
complex17 = complex15.sinh()
complex18 = Complex.ZERO
complex19 = complex10.acos()
boolean1 = complex0.isInfinite()
complex20 = complex3.cos()
complex21 = complex9.add_original(complex19)
complex22 = complex5.add(complex14)

# Test 4
# --- translated method: test4_dup1 ---
complex0 = Complex(0.0, 0.0)
complexField0 = complex0.INF.getField()
complex1 = complex0.ZERO.tan()
complex2 = Complex.INF
complex3 = complex0.ZERO.cos()
complex4 = complex2.INF.multiply(1826.232654879)
complex5 = complex4.I.add(complex2)

# Test 1439
# --- translated method: test1439 ---
complex0 = Complex.ZERO
complex1 = complex0.atan()
double0 = Double.POSITIVE_INFINITY
complex2 = Complex(Double.POSITIVE_INFINITY, (-4115.85826003359))
complex3 = complex2.multiply((-4115.85826003359))
complex4 = complex1.tan()
complex5 = Complex.ZERO
complex6 = complex5.add(complex3)
complex7 = complex0.conjugate()
complex8 = complex5.sqrt()
complex9 = complex4.sqrt()
complex10 = Complex.ONE
complex11 = complex7.add(complex6)

# Test 1928
# --- translated method: test1928 ---
complex0 = Complex.INF
complex1 = complex0.acos()
complex2 = complex0.asin()
complex3 = complex0.divide(complex2)
int0 = complex0.hashCode()
complex4 = Complex.ONE
complex5 = complex4.multiply(complex1)
complex6 = complex0.atan()
complex7 = Complex.NaN
complex8 = complex7.add(complex4)

# Test 242
# --- translated method: test242 ---
complex0 = Complex.I
string0 = complex0.ONE.toString()
complex1 = Complex(3648.5992, (-275.4039061905))
complex2 = complex0.I.add(complex1)

# Test 4
# --- translated method: test4_dup2 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.tanh()
complex2 = complex1.multiply(complex0)
complex3 = complex0.ONE.negate()
double0 = complex3.I.getArgument()
complex4 = complex0.ZERO.sin()
complex5 = complex0.sqrt1z()
complex6 = complex5.sqrt()
complex7 = complex6.acos()
complex8 = complex0.atan()
double1 = complex5.abs()
complex9 = complex5.atan()
complex10 = complex9.INF.cos()
complex11 = Complex.I
boolean0 = complex8.equals(complex11)
complex12 = complex2.sinh()
complex13 = complex12.ZERO.add(complex8)

# Test 783
# --- translated method: test783 ---
complex0 = Complex.ZERO
complex1 = complex0.acos()
complex2 = complex0.acos()
double0 = complex2.abs()
complex3 = complex2.asin()
complex4 = complex0.tan()
string0 = complex1.toString()
complex5 = complex2.divide(complex4)
complex6 = complex4.multiply(JDouble(2028))
complex7 = complex1.log()
double1 = complex2.getArgument()
complex8 = complex6.add(complex3)

# Test 8
# --- translated method: test8_dup1 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.exp()
int0 = complex0.ONE.hashCode()
complex2 = complex0.NaN.sqrt()
complex3 = complex0.negate()
complex4 = complex1.sqrt()
double0 = complex4.NaN.getArgument()
complex5 = complex1.add(complex0)

# Test 8
# --- translated method: test8_dup2 ---
complex0 = Complex.ONE
complex1 = complex0.atan()
complex2 = complex0.NaN.multiply(complex1)
complex3 = complex1.add_original(complex0)
complex4 = complex0.add(complex1)
complex5 = complex4.ZERO.createComplex(0.0, (-474.343405890126))
complex6 = complex1.sin()
double0 = complex6.INF.abs()
double1 = complex6.INF.abs()
complex7 = complex3.negate()
complex8 = complex7.ONE.multiply(complex3)
complex9 = complex2.INF.sinh()
int0 = complex9.INF.hashCode()
int1 = complex9.NaN.hashCode()
complex10 = complex2.ONE.subtract(complex7)
complex11 = complex7.I.divide(complex3)
string0 = complex2.toString()
complex12 = complex7.NaN.tan()
complex13 = complex7.ZERO.multiply(0.0)
complex14 = complex2.exp()
complex15 = complex7.add(complex3)

# Test 4
# --- translated method: test4_dup3 ---
complex0 = Complex.INF
string0 = complex0.I.toString()
object0 = complex0.ZERO.readResolve()
complex1 = complex0.createComplex(1.5707963267948966, (-1193.4896))
complex2 = complex0.sinh()
int0 = complex2.I.hashCode()
complex3 = complex0.ZERO.conjugate()
complex4 = complex1.I.conjugate()
complex5 = complex0.cosh()
complex6 = complex5.subtract(complex1)
complex7 = complex1.subtract(complex0)
complex8 = complex1.tanh()
complex9 = complex8.ZERO.conjugate()
complex10 = complex3.acos()
double0 = complex8.I.getArgument()
complex11 = complex7.exp()
complex12 = complex3.divide(complex7)
complex13 = complex3.sqrt1z()
complex14 = complex3.sinh()
int1 = complex3.hashCode()
complex15 = complex0.subtract(complex2)
complex16 = complex3.add(complex13)

# Test 2
# --- translated method: test2_dup3 ---
complex0 = Complex.INF
complex1 = Complex.ZERO
complex2 = complex0.ONE.subtract(complex1)
complex3 = complex2.I.conjugate()
complex4 = complex0.ZERO.cosh()
complex5 = complex0.tan()
int0 = complex1.I.hashCode()
int1 = complex4.hashCode()
complex6 = complex0.I.negate()
list0 = complex1.I.nthRoot(659)
complex7 = complex0.INF.exp()
complex8 = complex1.createComplex(2.85040095144011776E17, (-4112.149516248815))
double0 = complex1.I.getArgument()
complex9 = complex0.add(complex3)

# Test 4058
# --- translated method: test4058 ---
complex0 = Complex.ONE
double0 = complex0.getArgument()
complex1 = complex0.I.tan()
complex2 = complex0.sinh()
complex3 = complex1.add(complex0)
complex4 = complex1.acos()
complex5 = Complex.ONE
double1 = complex5.abs()
boolean0 = complex2.isNaN()
complex6 = complex1.log()
string0 = complex5.toString()
string1 = complex6.toString()
complex7 = complex5.cos()
complex8 = complex1.pow(complex3)
complex9 = complex8.sqrt1z()
complex10 = complex1.asin()
complex11 = complex0.negate()
complex12 = Complex.ONE
complex13 = Complex.INF
complex14 = complex0.multiply(complex2)
complex15 = Complex.ONE
complex16 = Complex.NaN
complex17 = Complex.INF
complex18 = complex17.conjugate()
complex19 = Complex.NaN
complex20 = complex19.add(complex17)

# Test 8
# --- translated method: test8_dup3 ---
complex0 = Complex(285.977861012, 285.977861012)
complex1 = complex0.cosh()
complex2 = complex0.asin()
boolean0 = complex0.isInfinite()
complex3 = Complex.NaN
complex4 = complex0.divide(complex3)
int0 = (-1720)
complex5 = complex4.INF.cos()
complex6 = complex5.ONE.tan()
complex7 = complex3.ONE.add(complex4)

# Test 1422
# --- translated method: test1422 ---
complex0 = Complex.ONE
complex1 = complex0.ONE.negate()
complex2 = complex0.asin()
complex3 = complex0.ONE.pow(complex1)
complex4 = complex2.I.conjugate()
complex5 = complex2.add(complex0)
complex6 = complex1.add(complex4)

# Test 32
# --- translated method: test32 ---
complex0 = Complex.NaN
complex1 = complex0.ONE.asin()
complex2 = complex1.ZERO.add(complex0)
double0 = complex0.getArgument()
complex3 = complex0.NaN.cos()
complex4 = complex1.add(complex2)

# Test 2
# --- translated method: test2_dup4 ---
complex0 = Complex.INF
double0 = complex0.getArgument()
complex1 = complex0.sinh()
complex2 = complex1.ONE.sqrt()
complex3 = complex2.I.tanh()
complex4 = complex1.ONE.sinh()
int0 = complex2.ZERO.hashCode()
complex5 = complex1.INF.asin()
complex6 = complex0.ONE.sqrt1z()
complex7 = complex1.createComplex(0.7853981633974483, 0.7853981633974483)
complex8 = complex7.pow(complex4)
complex9 = complex6.conjugate()
complex10 = complex6.I.add_original(complex1)
complex11 = complex1.tan()
int1 = complex11.NaN.hashCode()
complex12 = complex9.I.cosh()
int2 = complex12.ZERO.hashCode()
complex13 = complex11.negate()
complex14 = complex1.multiply(0.7853981633974483)
complex15 = complex10.INF.add(complex8)

# Test 18
# --- translated method: test18_dup1 ---
complex0 = Complex.ZERO
object0 = complex0.readResolve()
complex1 = complex0.log()
complex2 = complex1.ZERO.conjugate()
complex3 = complex2.cosh()
complexField0 = complex0.getField()
boolean0 = complex0.isInfinite()
complex4 = complex1.ZERO.sinh()
int0 = complex1.hashCode()
double0 = complex4.ONE.getArgument()
complex5 = complex1.INF.subtract(complex0)
complex6 = complex0.pow(complex1)
complex7 = complex6.ONE.sin()
complex8 = complex7.ZERO.log()
complex9 = complex8.INF.asin()
double1 = complex0.abs()
complex10 = complex0.ZERO.pow(complex2)
complex11 = complex10.ONE.divide(complex7)
boolean1 = complex6.equals(complex4)
complex12 = complex6.sin()
complex13 = complex4.tan()
double2 = complex4.getImaginary()
complex14 = complex0.add(complex12)

# Test 1949
# --- translated method: test1949 ---
complex0 = Complex.INF
double0 = complex0.getReal()
double1 = complex0.getReal()
complex1 = Complex.ZERO
complex2 = complex1.atan()
complex3 = complex0.acos()
int0 = complex0.hashCode()
complex4 = Complex.ONE
complexField0 = complex0.ZERO.getField()
complex5 = complex4.createComplex(Double.POSITIVE_INFINITY, 0.0)
complex6 = Complex.I
complex7 = complex6.subtract(complex3)
int1 = complex3.hashCode()
double2 = complex4.getImaginary()
complex8 = complex5.I.add(complex4)

# Test 910
# --- translated method: test910 ---
complex0 = Complex.ONE
complex1 = Complex.ZERO
boolean0 = complex0.isInfinite()
complex2 = complex0.exp()
complex3 = Complex.ZERO
complex4 = complex0.sin()
object0 = complex3.readResolve()
complex5 = Complex.INF
boolean1 = complex3.equals(complex5)
string0 = complex1.toString()
complex6 = complex4.add(complex3)
complex7 = complex4.negate()
complex8 = complex2.conjugate()
complex9 = complex1.cosh()
complex10 = complex6.add(complex9)

# Test 16
# --- translated method: test16_dup1 ---
complex0 = Complex.ZERO
complex1 = Complex.NaN
complex2 = complex1.NaN.acos()
complex3 = complex0.ONE.add(complex1)

# Test 12
# --- translated method: test12_dup1 ---
complex0 = Complex.NaN
double0 = complex0.abs()
int0 = complex0.ZERO.hashCode()
complex1 = Complex.I
complex2 = complex0.subtract(complex1)
complex3 = complex0.INF.add(complex1)

# Test 74
# --- translated method: test74 ---
complex0 = Complex.I
complex1 = complex0.NaN.tanh()
complex2 = complex0.conjugate()
complex3 = complex0.I.add_original(complex2)
object0 = complex3.I.readResolve()
double0 = complex3.ZERO.abs()
complex4 = complex1.tanh()
complex5 = complex3.I.add(complex1)
double1 = complex2.I.getArgument()
complex6 = complex1.ONE.add(complex3)

# Test 12
# --- translated method: test12_dup2 ---
complex0 = Complex.I
complex1 = complex0.NaN.createComplex((-563.244301686), 2205.17347024)
complexField0 = complex0.getField()
complex2 = complex0.multiply(complex1)
complex3 = complex2.INF.createComplex(2205.17347024, 2205.17347024)
complex4 = complex1.INF.sinh()
complex5 = complex0.createComplex(2205.17347024, (-2001.16891711106))
complex6 = complex5.ONE.sqrt1z()
complexField1 = complex0.getField()
complex7 = complex0.multiply(complex1)
complex8 = complex5.atan()
complex9 = complex8.I.multiply(0.0)
complex10 = complex1.sinh()
complex11 = complex8.add(complex7)

# Test 394
# --- translated method: test394 ---
complex0 = Complex.ONE
complex1 = Complex.ONE
complex2 = complex0.I.add(complex1)
list0 = complex2.I.nthRoot(286)
complex3 = Complex(913.526339504206, 687.00444)
complex4 = complex0.NaN.tan()
complex5 = complex0.multiply(complex3)
complex6 = complex5.ZERO.tanh()
complex7 = complex5.ONE.divide(complex3)
complex8 = complex2.subtract(complex6)
complex9 = complex3.add(complex2)

# Test 151
# --- translated method: test151 ---
complex0 = Complex(1550.0933666975, 1550.0933666975)
complex1 = Complex.INF
complex2 = complex0.ZERO.add_original(complex1)
double0 = complex1.abs()
complex3 = complex0.asin()
double1 = complex1.getArgument()
double2 = complex0.getArgument()
complex4 = complex1.tanh()
complex5 = complex2.pow(complex4)
complex6 = complex2.sqrt1z()
complex7 = complex2.add(complex3)

# Test 38
# --- translated method: test38 ---
complex0 = Complex.INF
complex1 = complex0.INF.createComplex((-929.118486104), 292.1444)
double0 = complex1.abs()
complexField0 = complex0.getField()
complex2 = complex1.ONE.cos()
complex3 = complex0.exp()
complex4 = complex3.I.acos()
double1 = complex1.getImaginary()
complex5 = complex1.asin()
complex6 = complex2.sqrt1z()
complex7 = complex6.divide(complex4)
complex8 = complex5.I.cosh()
double2 = complex1.getReal()
complex9 = complex8.ONE.multiply(292.1444)
complex10 = complex4.cosh()
complex11 = complex2.cosh()
int0 = complex5.hashCode()
double3 = complex10.getArgument()
complex12 = complex0.atan()
complex13 = complex5.add(complex11)
double4 = complex12.getImaginary()
double5 = complex1.abs()
complex14 = complex11.add(complex13)

# Test 2
# --- translated method: test2_dup5 ---
complex0 = Complex.INF
complex1 = complex0.conjugate()
complex2 = complex0.sinh()
complex3 = complex2.INF.multiply(complex1)
complex4 = Complex.INF
complex5 = complex3.NaN.subtract(complex4)
list0 = complex5.ZERO.nthRoot(1282)
double0 = complex1.ONE.abs()
complex6 = complex3.I.createComplex(2914.9851706, 0.0)
complex7 = Complex(554.9, 0.0)
complexField0 = complex7.INF.getField()
complex8 = complex6.INF.add(complex7)
complex9 = complex0.pow(complex1)
complex10 = complex1.ZERO.add_original(complex2)
complex11 = complex0.createComplex(1548.3972709, 1548.3972709)
complex12 = complex11.negate()
string0 = complex12.ZERO.toString()
complex13 = complex12.add(complex1)

# Test 925
# --- translated method: test925 ---
complex0 = Complex.NaN
complex1 = complex0.ZERO.asin()
complex2 = complex0.multiply(complex1)
double0 = complex1.getArgument()
complex3 = complex1.add(complex2)
complex4 = complex0.subtract(complex3)
complex5 = Complex(-0.0, -0.0)
complex6 = complex0.multiply(complex3)
complex7 = complex4.add_original(complex2)
complex8 = complex1.sqrt()
boolean0 = complex6.isNaN()
complex9 = complex5.add(complex8)
complex10 = complex6.exp()
complex11 = complex0.acos()
object0 = complex2.readResolve()
complex12 = complex4.atan()
complex13 = complex6.add(complex3)

# Test 26
# --- translated method: test26 ---
complex0 = Complex.NaN
boolean0 = complex0.isNaN()
complex1 = Complex.I
complex2 = complex0.INF.multiply(complex1)
double0 = complex1.ONE.getArgument()
complex3 = complex0.add(complex1)
complex4 = complex3.subtract(complex0)
complex5 = Complex.NaN
complex6 = complex3.ONE.multiply(complex5)
complex7 = complex5.INF.add_original(complex3)
complex8 = complex7.I.sqrt()
boolean1 = complex0.isNaN()
complex9 = complex2.add(complex5)
complex10 = complex9.exp()
complex11 = complex2.I.acos()
object0 = complex1.readResolve()
complex12 = complex9.atan()
complex13 = complex9.add(complex0)

# Test 1647
# --- translated method: test1647 ---
complex0 = Complex(0.0, 0.0)
complex1 = Complex.INF
complex2 = complex0.add_original(complex1)
complex3 = complex2.add(complex0)

# Test 88
# --- translated method: test88_dup1 ---
complex0 = Complex.NaN
complex1 = complex0.INF.log()
complex2 = Complex(0.3999999761581421, 0.3999999761581421)
complex3 = complex1.ONE.conjugate()
complex4 = complex3.I.log()
complex5 = complex0.subtract(complex2)
complex6 = complex5.I.atan()
complex7 = complex2.ZERO.sinh()
complex8 = complex2.tan()
boolean0 = complex0.equals(complex1)
complex9 = complex1.negate()
complex10 = complex9.INF.sqrt()
string0 = complex8.ONE.toString()
double0 = complex10.I.abs()
complex11 = complex8.createComplex(0.3999999761581421, 0.3999999761581421)
string1 = complex9.toString()
complex12 = complex10.add(complex9)

# Test 26
# --- translated method: test26_dup1 ---
complex0 = Complex.NaN
complex1 = Complex(880.387569959711, (-2.356194490192345))
complex2 = complex1.ONE.asin()
complex3 = complex0.NaN.pow(complex1)
complex4 = complex3.ONE.add(complex0)

# Test 2
# --- translated method: test2_dup6 ---
complex0 = Complex.NaN
complex1 = complex0.exp()
complex2 = complex0.add(complex1)

# Test 5399
# --- translated method: test5399 ---
complex0 = Complex.I
int0 = complex0.I.hashCode()
complex1 = complex0.log()
complex2 = complex1.cosh()
complex3 = complex2.pow(complex0)
complex4 = complex0.add(complex3)

# Test 5378
# --- translated method: test5378 ---
complex0 = Complex.I
int0 = complex0.I.hashCode()
complex1 = complex0.log()
complex2 = complex1.cosh()
complex3 = complex2.pow(complex0)
complex4 = complex0.add(complex3)

# Test 420
# --- translated method: test420 ---
complex0 = Complex.ONE
complex1 = complex0.log()
complex2 = Complex.I
complex3 = complex2.add_original(complex0)
complex4 = complex1.add(complex3)

# Test 2993
# --- translated method: test2993 ---
complex0 = Complex.NaN
double0 = complex0.ZERO.getArgument()
complex1 = complex0.tan()
complex2 = complex1.ONE.add(complex0)
complex3 = complex2.NaN.add(complex1)

# Test 2842
# --- translated method: test2842 ---
complex0 = Complex.NaN
double0 = complex0.ZERO.getArgument()
complex1 = complex0.tan()
complex2 = complex1.ONE.add(complex0)
complex3 = complex2.NaN.add(complex1)

# Test 30
# --- translated method: test30 ---
complex0 = Complex.ONE
complex1 = complex0.ZERO.cosh()
complex2 = complex0.I.sinh()
complex3 = Complex.ZERO
complex4 = complex2.I.divide(complex3)
complex5 = complex1.NaN.log()
complex6 = complex1.ONE.sqrt1z()
complex7 = complex6.I.sin()
object0 = complex0.readResolve()
complex8 = Complex.ONE
complex9 = complex1.ZERO.log()
complex10 = complex1.I.cos()
complexField0 = complex8.getField()
complex11 = complex1.NaN.multiply(complex3)
int0 = complex11.hashCode()
complex12 = complex0.add_original(complex8)
complex13 = complex12.add(complex8)

# Test 2
# --- translated method: test2_dup7 ---
complex0 = Complex.ZERO
complex1 = complex0.conjugate()
complex2 = complex0.multiply(412.5633)
complex3 = complex0.cos()
complex4 = complex2.pow(complex3)
complex5 = complex1.add(complex2)

# Test 134
# --- translated method: test134 ---
complex0 = Complex.ONE
complex1 = Complex.ONE
complex2 = complex0.INF.divide(complex1)
complex3 = complex0.exp()
complex4 = complex0.pow(complex1)
complex5 = complex1.sqrt1z()
int0 = complex3.hashCode()
complex6 = complex3.tanh()
complex7 = complex0.add(complex6)
complex8 = complex5.subtract(complex7)
double0 = complex3.getReal()
double1 = complex7.abs()
complex9 = Complex.INF
complex10 = complex9.sqrt1z()
complex11 = Complex.INF
complex12 = complex0.sinh()
complex13 = Complex.ZERO
int1 = complex13.hashCode()
complex14 = Complex.ZERO
complex15 = complex14.add(complex7)

# Test 12
# --- translated method: test12_dup3 ---
complex0 = Complex.I
complex1 = Complex.I
complex2 = complex1.NaN.conjugate()
int0 = complex2.INF.hashCode()
complex3 = complex0.ONE.add_original(complex1)
complex4 = Complex.ZERO
complex5 = complex0.divide(complex4)
complex6 = Complex.ZERO
double0 = complex1.INF.abs()
boolean0 = complex1.equals(complex6)
complex7 = complex5.sin()
complex8 = complex7.I.exp()
complex9 = complex7.exp()
complex10 = complex5.add(complex9)

# Test 10
# --- translated method: test10 ---
complex0 = Complex.ONE
complex1 = Complex.I
complex2 = complex1.INF.add_original(complex0)
complex3 = complex2.ONE.conjugate()
complex4 = complex3.INF.divide(complex0)
boolean0 = complex0.equals(complex1)
complex5 = complex1.sqrt1z()
string0 = complex5.ONE.toString()
complex6 = complex5.NaN.divide(complex3)
complex7 = complex4.ZERO.sin()
complex8 = complex4.NaN.exp()
complex9 = complex0.acos()
complex10 = complex2.divide(complex9)
double0 = complex10.NaN.abs()
complex11 = Complex(0.0, 2501.848)
complex12 = complex11.tan()
complex13 = complex11.NaN.tanh()
complex14 = complex11.NaN.multiply(2501.848)
complex15 = complex3.add(complex11)
complex16 = complex15.I.divide(complex4)
double1 = complex10.getReal()
complex17 = complex10.I.pow(complex2)
complex18 = complex15.asin()
complex19 = complex15.add(complex8)

# Test 3621
# --- translated method: test3621 ---
complex0 = Complex.ONE
complex1 = complex0.NaN.atan()
complex2 = complex1.ZERO.add(complex0)

# Test 12
# --- translated method: test12_dup4 ---
complex0 = Complex.ONE
complex1 = Complex.INF
complex2 = complex1.INF.negate()
complex3 = complex0.INF.multiply(complex1)
complexField0 = complex0.getField()
complex4 = complex0.acos()
complex5 = complex4.add(complex3)

# Test 2654
# --- translated method: test2654 ---
complex0 = Complex.INF
complex1 = complex0.asin()
complex2 = complex0.acos()
complex3 = complex2.sqrt1z()
object0 = complex2.readResolve()
complex4 = complex3.subtract(complex0)
complex5 = complex2.divide(complex1)
string0 = complex2.toString()
complex6 = complex1.sqrt1z()
complex7 = complex4.add_original(complex0)
complex8 = Complex(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
complex9 = complex8.sin()
object1 = complex9.readResolve()
complex10 = complex1.multiply(Double.POSITIVE_INFINITY)
complex11 = complex4.sqrt1z()
complex12 = complex1.multiply(complex0)
complex13 = complex10.exp()
complex14 = complex7.tan()
complex15 = complex4.tan()
complex16 = complex0.add(complex14)

# Test 3667
# --- translated method: test3667 ---
complex0 = Complex.ZERO
complex1 = complex0.conjugate()
complex2 = complex1.createComplex(1.5707963267948966, (-436.56))
complex3 = complex1.negate()
complex4 = complex1.log()
complex5 = complex2.atan()
complex6 = complex1.cos()
complex7 = complex0.acos()
double0 = complex2.getReal()
boolean0 = complex6.isNaN()
complex8 = complex0.atan()
complexField0 = complex7.getField()
complex9 = complex1.add(complex8)
complex10 = Complex.ONE
complex11 = complex10.createComplex(2063.68309657402, 1.5707963267948966)
complex12 = complex11.ONE.createComplex((-436.56), 0.0)
double1 = complex10.getImaginary()
complex13 = Complex.NaN
boolean1 = complex6.equals(complex8)
complex14 = Complex.I
complex15 = Complex(2949.0, 1555.0)
complex16 = complex14.multiply(complex8)
complex17 = Complex((-436.56), 3.141592653589793)
complex18 = Complex(2949.0, 2949.0)
complex19 = complex9.cos()
complex20 = complex4.tan()
complex21 = Complex.ZERO
complex22 = complex21.add(complex17)

# Test 26
# --- translated method: test26_dup2 ---
complex0 = Complex.I
complex1 = complex0.ONE.log()
double0 = complex0.getArgument()
complex2 = complex1.I.subtract(complex0)
complex3 = complex0.I.acos()
int0 = complex0.hashCode()
complex4 = complex1.acos()
complex5 = complex2.add(complex1)

# Test 3070
# --- translated method: test3070 ---
complex0 = Complex.INF
string0 = complex0.I.toString()
double0 = complex0.getReal()
object0 = complex0.readResolve()
complex1 = complex0.sqrt1z()
complex2 = complex0.acos()
complex3 = complex2.add(complex0)
string1 = complex0.toString()
complex4 = Complex.NaN
double1 = complex4.getArgument()
complex5 = Complex.NaN
complex6 = complex5.sqrt1z()
complex7 = complex4.add(complex6)
complex8 = complex1.tanh()
complex9 = Complex.I
complex10 = complex8.exp()
complex11 = complex1.NaN.cosh()
int0 = complex5.hashCode()
complex12 = complex4.atan()
complex13 = complex0.pow(complex2)
complex14 = complex10.log()
complex15 = complex13.tan()
complex16 = complex15.I.add(complex7)

# Test 1221
# --- translated method: test1221 ---
complex0 = Complex.INF
complex1 = JObject(complex0.readResolve(), JClass("org.apache.commons.math.complex.Complex"))
boolean0 = complex0.equals(complex1)
complex2 = Complex.ZERO
string0 = complex2.I.toString()
complex3 = complex2.ZERO.createComplex(1.0, 1.0)
complexField0 = complex2.ONE.getField()
complex4 = complex0.INF.add(complex2)
complex5 = complex0.add_original(complex1)
complex6 = complex3.INF.divide(complex4)
complex7 = complex1.atan()
double0 = complex5.abs()
complex8 = complex3.add(complex4)

# Test 1262
# --- translated method: test1262 ---
complex0 = Complex.ONE
complex1 = complex0.log()
string0 = complex0.NaN.toString()
complex2 = complex0.log()
string1 = complex0.toString()
complex3 = complex0.atan()
complex4 = complex3.I.asin()
complex5 = complex2.I.sqrt1z()
complex6 = complex5.INF.add_original(complex1)
list0 = complex3.nthRoot(1)
complexField0 = complex1.I.getField()
complex7 = complex2.pow(complex3)
complex8 = complex4.ZERO.conjugate()
double0 = complex1.getImaginary()
list1 = complex4.nthRoot(1)
complex9 = complex7.asin()
int0 = complex9.ONE.hashCode()
complex10 = complex3.pow(complex1)
complex11 = Complex.ZERO
complex12 = complex10.add(complex11)

# Test 8
# --- translated method: test8_dup4 ---
complex0 = Complex.NaN
complex1 = complex0.INF.exp()
complex2 = complex0.ZERO.sqrt()
complex3 = complex1.I.add(complex0)
complex4 = complex3.ZERO.asin()
double0 = complex0.NaN.abs()
complex5 = complex1.ZERO.asin()
complex6 = complex0.pow(complex2)
complex7 = complex6.INF.cos()
complex8 = complex6.I.acos()
complex9 = complex6.ZERO.cosh()
complex10 = complex9.INF.createComplex(90.78636960912, 4827.90418771)
complex11 = complex9.INF.cosh()
double1 = complex0.getImaginary()
complex12 = complex2.asin()
complex13 = complex12.ZERO.sqrt1z()
complex14 = complex1.pow(complex2)
complex15 = complex14.ONE.tanh()
complex16 = complex14.tanh()
object0 = complex2.NaN.readResolve()
complexField0 = complex16.ZERO.getField()
complex17 = complex2.NaN.tan()
complex18 = complex14.pow(complex1)
complex19 = complex18.NaN.sqrt1z()
complex20 = Complex.I
complex21 = complex0.add(complex20)

# Test 44
# --- translated method: test44_dup1 ---
complex0 = Complex.INF
complex1 = complex0.I.multiply((-0.1666666567325592))
double0 = complex0.getReal()
complex2 = complex1.ONE.cos()
complex3 = complex1.NaN.add(complex2)

# Test 1224
# --- translated method: test1224 ---
complex0 = Complex.INF
complex1 = complex0.ONE.atan()
complex2 = complex0.acos()
complex3 = Complex((-826.5), 8.0E298)
complex4 = complex3.add_original(complex2)
complex5 = complex3.tan()
complex6 = complex3.tan()
complex7 = Complex.I
complex8 = complex2.add(complex7)

# Test 2
# --- translated method: test2_dup8 ---
complex0 = Complex((-2877.8), 1.0E-6)
complex1 = complex0.ONE.exp()
complex2 = complex1.ZERO.cosh()
complex3 = complex0.atan()
complex4 = complex3.add(complex0)

# Test 2
# --- translated method: test2_dup9 ---
complex0 = Complex.ZERO
complex1 = complex0.ONE.log()
complex2 = complex0.log()
complex3 = complex0.negate()
complex4 = complex3.NaN.exp()
complex5 = complex4.NaN.acos()
complex6 = complex3.ZERO.multiply(complex1)
complex7 = complex6.add(complex4)

# Test 404
# --- translated method: test404 ---
complex0 = Complex.ONE
complexField0 = complex0.getField()
complex1 = complex0.INF.exp()
complex2 = complex1.ZERO.add(complex0)
object0 = complex2.readResolve()
complex3 = complex0.sin()
complex4 = complex0.sinh()
complex5 = complex0.add(complex2)
int0 = 8
list0 = complex5.nthRoot(8)
list1 = complex4.nthRoot(136)
complex6 = complex2.cos()
complex7 = complex4.conjugate()
complex8 = complex7.cosh()
complex9 = Complex.ONE
complex10 = complex9.add(complex0)

# Test 18
# --- translated method: test18_dup2 ---
complex0 = Complex.I
complex1 = complex0.NaN.asin()
complex2 = Complex.ZERO
complex3 = complex0.NaN.multiply(complex2)
object0 = complex0.ZERO.readResolve()
complex4 = complex0.ZERO.multiply((-246.19592484))
complex5 = complex0.sin()
complex6 = complex0.multiply(complex5)
complex7 = complex6.cos()
complex8 = complex5.NaN.pow(complex1)
complex9 = complex1.acos()
complex10 = complex0.add(complex9)

# Test 6302
# --- translated method: test6302 ---
complex0 = Complex.INF
complex1 = complex0.acos()
complex2 = complex0.INF.tanh()
complexField0 = complex0.getField()
complex3 = complex1.subtract(complex0)
complex4 = complex3.ONE.subtract(complex0)
complex5 = complex3.sqrt()
complex6 = complex5.ONE.cosh()
complex7 = complex0.sqrt1z()
double0 = complex7.abs()
complex8 = complex0.I.cosh()
complex9 = complex7.NaN.atan()
complex10 = complex9.ONE.multiply((-680.312))
complex11 = complex8.ZERO.pow(complex4)
complex12 = complex4.tan()
string0 = complex4.toString()
double1 = complex8.getImaginary()
boolean0 = complex5.isInfinite()
complex13 = complex0.add(complex7)

# Test 3212
# --- translated method: test3212 ---
complex0 = Complex.ONE
complex1 = complex0.I.acos()
int0 = complex1.INF.hashCode()
boolean0 = complex0.isNaN()
complex2 = complex0.asin()
complex3 = complex2.ZERO.sqrt1z()
complex4 = complex3.ONE.log()
complex5 = Complex.I
complex6 = complex4.I.add(complex5)
complex7 = complex0.createComplex(2181.66713687, 2181.66713687)
complex8 = complex2.ZERO.add(complex1)

# Test 2801
# --- translated method: test2801 ---
complex0 = Complex.ONE
int0 = complex0.hashCode()
boolean0 = complex0.isNaN()
complex1 = complex0.asin()
complex2 = complex1.sqrt1z()
complex3 = complex2.log()
complex4 = Complex.I
complex5 = complex4.add(complex0)
complex6 = complex5.createComplex(2.0, 2570.222272)
complex7 = complex0.ZERO.cos()
complex8 = complex4.add(complex1)

# Test 10
# --- translated method: test10_dup1 ---
complex0 = Complex.ONE
string0 = complex0.NaN.toString()
complex1 = complex0.ZERO.sin()
complex2 = complex0.ONE.conjugate()
complex3 = complex2.I.multiply(complex0)
complex4 = complex3.INF.sqrt()
complex5 = complex1.NaN.add_original(complex0)
complex6 = complex5.ZERO.pow(complex2)
complex7 = complex6.conjugate()
complex8 = complex7.ZERO.conjugate()
complex9 = complex0.ONE.createComplex((-455), 0.0)
complex10 = complex0.add(complex1)

# Test 4
# --- translated method: test4_dup4 ---
double0 = 589.790513614099
complex0 = Complex(589.790513614099, (-2552.0))
complex1 = Complex.INF
complex2 = complex0.add(complex1)

# Test 2247
# --- translated method: test2247 ---
complex0 = Complex.ONE
boolean0 = complex0.isNaN()
complex1 = complex0.add(complex0)
complex2 = complex0.add_original(complex1)
complex3 = complex2.cos()
complex4 = complex0.atan()
string0 = complex1.toString()
object0 = complex0.readResolve()
complex5 = complex1.add(complex2)

# Test 50
# --- translated method: test50 ---
complex0 = Complex.ZERO
complex1 = Complex(0.0, 0.0)
complex2 = complex1.ZERO.sqrt1z()
complex3 = complex0.pow(complex1)
complex4 = complex1.tan()
complex5 = complex4.ONE.exp()
complexField0 = complex4.getField()
complex6 = complex0.NaN.multiply(4706.0)
complex7 = complex6.I.pow(complex1)
complex8 = complex1.multiply((-2561.9415996257744))
complex9 = complex8.ZERO.add(complex1)
complex10 = complex0.tan()
complex11 = complex2.INF.tan()
complex12 = complex3.sqrt()
complex13 = complex2.cosh()
complex14 = complex13.NaN.add(complex10)

# Test 1189
# --- translated method: test1189 ---
complex0 = Complex.INF
complex1 = Complex.INF
complex2 = complex0.add_original(complex1)
complex3 = complex0.subtract(complex1)
complex4 = complex3.I.add(complex2)

# Test 6
# --- translated method: test6_dup2 ---
complex0 = Complex.NaN
complex1 = complex0.NaN.negate()
object0 = complex1.ZERO.readResolve()
double0 = (-3242.1872176)
complex2 = complex0.INF.sinh()
complex3 = complex2.multiply(complex1)
double1 = complex1.abs()
complex4 = complex1.I.createComplex(1.0, (-3242.1872176))
complex5 = complex4.ONE.log()
string0 = complex5.ONE.toString()
complex6 = complex4.sin()
complex7 = complex0.sqrt1z()
object1 = complex7.readResolve()
complex8 = complex7.sqrt()
complex9 = complex1.acos()
complex10 = complex9.ZERO.tan()
complex11 = complex9.NaN.add(complex6)

# Test 1711
# --- translated method: test1711_dup1 ---
complex0 = Complex.I
complex1 = complex0.INF.asin()
complexField0 = complex0.getField()
complex2 = complex0.add(complex1)

# Test 40
# --- translated method: test40 ---
complex0 = Complex.NaN
complex1 = complex0.NaN.atan()
complex2 = complex0.ONE.cosh()
complex3 = Complex.I
complex4 = complex0.INF.cos()
complex5 = complex3.add(complex2)
complex6 = complex4.I.createComplex(0.0, 6.283185307179586)
complex7 = complex0.add(complex3)

# Test 3589
# --- translated method: test3589 ---
complex0 = Complex.ONE
complex1 = Complex((-1.7976931348623157E308), 6.283185307179586)
object0 = Object()
complex2 = Complex.ONE
complex3 = complex0.sinh()
double0 = complex1.abs()
complex4 = complex3.log()
complex5 = complex4.asin()
complex6 = Complex.ONE
complex7 = Complex(1.7976931348623157E308, 1.1073487273321576)
complex8 = Complex.NaN
complex9 = complex7.add(complex8)

# Test 2484
# --- translated method: test2484 ---
complex0 = Complex.ONE
complex1 = Complex((-1.7976931348623157E308), 6.283185307179586)
object0 = Object()
complex2 = Complex.INF
complex3 = Complex.ONE
complex4 = complex0.sinh()
double0 = complex1.abs()
complex5 = complex4.log()
complex6 = complex5.asin()
complex7 = Complex.ONE
complex8 = Complex(1.7976931348623157E308, 1.1073487273321576)
complex9 = Complex.I
complex10 = complex8.add(complex9)

# Test 887
# --- translated method: test887 ---
complex0 = Complex.INF
string0 = complex0.INF.toString()
boolean0 = complex0.isInfinite()
complex1 = complex0.acos()
int0 = complex0.hashCode()
complex2 = complex0.conjugate()
complex3 = complex1.add(complex2)

# Test 360
# --- translated method: test360 ---
complex0 = Complex.INF
string0 = complex0.INF.toString()
boolean0 = complex0.isInfinite()
complex1 = complex0.acos()
int0 = complex0.hashCode()
complex2 = complex0.conjugate()
complex3 = complex1.add(complex2)

# Test 4
# --- translated method: test4_dup5 ---
complex0 = Complex.ZERO
complex1 = complex0.log()
complex2 = complex1.INF.cos()
complex3 = complex2.ONE.negate()
complex4 = complex3.INF.multiply(Double.NaN)
complex5 = complex2.NaN.subtract(complex0)
complex6 = complex5.I.sinh()
complex7 = complex6.cos()
complex8 = complex6.INF.add(complex0)

# Test 14
# --- translated method: test14_dup2 ---
complex0 = Complex.ZERO
complex1 = complex0.INF.sin()
complex2 = complex1.NaN.sqrt1z()
complex3 = complex2.I.acos()
complex4 = complex3.ZERO.subtract(complex1)
complex5 = complex0.createComplex(0.0, (-122.7043394769))
complex6 = complex5.INF.tanh()
complex7 = complex0.multiply(complex5)
complex8 = complex5.ZERO.subtract(complex1)
complex9 = complex7.negate()
double0 = complex7.abs()
complex10 = complex5.acos()
boolean0 = complex2.equals(complex5)
double1 = complex7.getArgument()
complex11 = Complex.NaN
complex12 = complex11.INF.asin()
complex13 = complex6.I.negate()
complex14 = complex1.add(complex11)
complex15 = complex14.NaN.exp()
complex16 = complex15.INF.exp()
complex17 = complex5.createComplex((-122.7043394769), 2759.184313897)
string0 = complex0.toString()
complex18 = complex12.divide(complex5)
double2 = complex11.getReal()
complex19 = complex6.cosh()
complex20 = complex14.pow(complex2)
int0 = complex18.hashCode()
complex21 = complex13.I.add_original(complex6)
double3 = complex0.abs()
object0 = complex13.readResolve()
complex22 = complex18.tanh()
complex23 = complex22.INF.add_original(complex11)
complex24 = complex8.add(complex3)

# Test 1920
# --- translated method: test1920 ---
complex0 = Complex.I
complex1 = complex0.multiply(830.1544429394429)
object0 = complex1.INF.readResolve()
complex2 = complex0.negate()
complex3 = complex2.ZERO.asin()
complex4 = complex2.sqrt1z()
complex5 = complex4.NaN.multiply(complex0)
complex6 = complex0.divide(complex3)
complex7 = complex2.add(complex3)
complex8 = complex7.atan()
complex9 = complex2.multiply(complex5)
string0 = complex8.toString()
complex10 = complex7.negate()
complex11 = complex7.add_original(complex10)
complex12 = complex3.sinh()
double0 = complex1.getImaginary()
complex13 = complex4.tan()
complex14 = Complex.NaN
complex15 = complex3.multiply(830.1544429394429)
complex16 = complex11.add(complex3)

# Test 1123
# --- translated method: test1123 ---
complex0 = Complex.I
complex1 = Complex.INF
complex2 = complex0.ONE.add(complex1)
complex3 = complex2.ONE.subtract(complex1)
complex4 = complex2.I.conjugate()
complex5 = Complex.ZERO
complex6 = complex3.divide(complex2)
int0 = complex1.ZERO.hashCode()
complex7 = complex0.add(complex2)

# Test 535
# --- translated method: test535 ---
complex0 = Complex.INF
complex1 = complex0.ZERO.sqrt()
complex2 = complex1.ZERO.createComplex(2346.166873995957, 2346.166873995957)
complex3 = complex2.ZERO.sqrt()
complex4 = JObject(complex3.ONE.readResolve(), JClass("org.apache.commons.math.complex.Complex"))
complex5 = complex0.INF.add_original(complex1)
complex6 = complex4.cosh()
complex7 = complex5.sinh()
complex8 = complex2.createComplex((-1400.779209), 2346.166873995957)
complex9 = Complex(403.55222488, 0.272019649514069)
complex10 = complex0.NaN.createComplex(79.5905409301316, (-1400.779209))
complex11 = complex9.add_original(complex5)
complex12 = complex2.log()
double0 = complex7.abs()
complex13 = Complex.ZERO
complex14 = complex13.add(complex11)
