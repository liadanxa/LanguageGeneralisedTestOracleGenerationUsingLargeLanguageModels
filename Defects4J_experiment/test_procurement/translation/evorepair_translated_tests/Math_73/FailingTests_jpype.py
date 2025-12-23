# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_73\FailingTests.java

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
from org.apache.commons.math.analysis import UnivariateRealFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionLagrangeForm
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionNewtonForm
from org.apache.commons.math.analysis.polynomials import PolynomialSplineFunction
from org.apache.commons.math.analysis.solvers import BrentSolver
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

# Test 14763
# --- translated method: test14763 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction0.negate()
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 14564
# --- translated method: test14564 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.negate()
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 14444
# --- translated method: test14444 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction0.subtract(polynomialFunction3)
polynomialFunction5 = polynomialFunction3.negate()
double1 = polynomialFunction1.value(1.3499794171197937E-7)
polynomialFunction6 = polynomialFunction0.negate()
double2 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction7 = polynomialFunction0.polynomialDerivative()
polynomialFunction8 = polynomialFunction0.add(polynomialFunction3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 14065
# --- translated method: test14065 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2)
double1 = polynomialFunction1.value(1.3499794171197937E-7)
polynomialFunction4 = polynomialFunction0.negate()
double2 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 14030
# --- translated method: test14030 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.negate()
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 13717
# --- translated method: test13717 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2)
double1 = polynomialFunction1.value(82.7451)
polynomialFunction4 = polynomialFunction0.negate()
double2 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 11284
# --- translated method: test11284 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction0.negate()
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.add(polynomialFunction3)
polynomialFunction7 = polynomialFunction0.negate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 8489
# --- translated method: test8489 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.negate()
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 3.146808798058434)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 15857
# --- translated method: test15857 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[1] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction1)
double0 = 20.259235564806563
double1 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, Double.POSITIVE_INFINITY, 20.259235564806563)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# endpoints do not specify an interval: [2,898.37, -1]
brentSolver0.solve(2898.370130088005, (-1.0))

# Test 15357
# --- translated method: test15357 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
doubleArray0[2] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1)
brentSolver1 = BrentSolver()
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = Double.POSITIVE_INFINITY
doubleArray1[1] = (-3222.294379211836)
doubleArray1[2] = (-3222.294379211836)
doubleArray1[3] = Double.POSITIVE_INFINITY
doubleArray1[4] = (-3222.294379211836)
polynomialFunction3 = PolynomialFunction(doubleArray1)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction4.derivative()
polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3)
polynomialFunction6 = polynomialFunction1.add(polynomialFunction4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783)

# Test 13385
# --- translated method: test13385 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
doubleArray0[2] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0)
brentSolver1 = BrentSolver(polynomialFunction1)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = Double.POSITIVE_INFINITY
doubleArray1[1] = (-3222.294379211836)
doubleArray1[2] = (-3222.294379211836)
doubleArray1[3] = (-3222.294379211836)
doubleArray1[4] = (-3222.294379211836)
polynomialFunction3 = PolynomialFunction(doubleArray1)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction4.derivative()
polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3)
polynomialFunction6 = polynomialFunction1.add(polynomialFunction4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783)

# Test 15377
# --- translated method: test15377 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
double0 = polynomialFunction0.value((-2179.271))
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 14766
# --- translated method: test14766 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0)
univariateRealFunction0 = polynomialFunction1.derivative()
brentSolver0.resetRelativeAccuracy()
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 14480
# --- translated method: test14480 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction1.derivative()
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction0.polynomialDerivative()
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 13653
# --- translated method: test13653 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
double0 = polynomialFunction0.value((-2179.271))
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction0.polynomialDerivative()
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 7727
# --- translated method: test7727 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction0.polynomialDerivative()
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 15864
# --- translated method: test15864 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
string0 = polynomialFunction4.toString()
polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction4)
string1 = polynomialFunction0.toString()
double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-54.63215436404131))
double1 = polynomialFunction1.value((-54.63215436404131))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=1,753.483, upper=0
brentSolver0.solve(1.0E-15, 1.0E-15, 1753.483196371803)

# Test 15326
# --- translated method: test15326 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 1.0E-15
doubleArray0[1] = 1.0E-15
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162))
double1 = polynomialFunction1.value((-79.162))
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=0, upper=0
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, 1.0E-6, 1.0E-15)

# Test 14935
# --- translated method: test14935 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction4)
string0 = polynomialFunction0.toString()
double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-54.63215436404131))
double1 = polynomialFunction1.value((-54.63215436404131))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=1,753.483, upper=0
brentSolver0.solve(1.0E-15, 1.0E-15, 1753.483196371803)

# Test 15821
# --- translated method: test15821 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
double1 = brentSolver0.getFunctionValue()
double2 = brentSolver0.solve((-3222.294379211836), (-1.0), (-2627.5462))
double3 = brentSolver0.solve((-3222.294379211836), 0.2238563983968133)
double4 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1.0355265033170076E-6)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=3.835, initial=0, upper=-0.998
brentSolver0.solve(3.834525772370764, (-0.9979145064914696), 0.0)

# Test 14165
# --- translated method: test14165 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0)
brentSolver1 = BrentSolver(polynomialFunction1)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = Double.POSITIVE_INFINITY
doubleArray1[4] = (-3222.294379211836)
doubleArray1[2] = (-3222.294379211836)
doubleArray1[3] = Double.POSITIVE_INFINITY
doubleArray1[4] = (-3222.294379211836)
polynomialFunction3 = PolynomialFunction(doubleArray1)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction4.derivative()
polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3)
polynomialFunction6 = polynomialFunction1.add(polynomialFunction4)
double0 = brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783)
double1 = brentSolver1.solve((-3201.1152964), 1654.6487090945163, 0.0)
double2 = brentSolver0.solve((-2246.0), 0.03783)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# function values at endpoints do not have different signs.  Endpoints: [-3,222.294, -1,434.89], Values: [-\u221E, -\u221E]
brentSolver1.solve((-3222.294379211836), (-1434.8902))

# Test 14787
# --- translated method: test14787 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), 709.07303, (-823.4536477829872))
polynomialFunction2 = PolynomialFunction(doubleArray0)
double1 = brentSolver0.getFunctionValue()
double2 = brentSolver0.solve((-3222.294379211836), (-1.0), (-2627.5462))
double3 = brentSolver0.solve((-3222.294379211836), 0.2238563983968133)
double4 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1.0355265033170076E-6)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=-1, upper=3.835
brentSolver0.solve(1.0355265033170076E-6, 3.834525772370764, (-1.0))

# Test 13445
# --- translated method: test13445 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction0)
brentSolver1 = BrentSolver(polynomialFunction1)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = Double.POSITIVE_INFINITY
doubleArray1[1] = (-3222.294379211836)
doubleArray1[2] = (-3222.294379211836)
doubleArray1[3] = Double.POSITIVE_INFINITY
doubleArray1[4] = (-3222.294379211836)
polynomialFunction3 = PolynomialFunction(doubleArray1)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction4.derivative()
polynomialFunction5 = polynomialFunction1.multiply(polynomialFunction3)
polynomialFunction6 = polynomialFunction1.add(polynomialFunction4)
double0 = 30.715851
double1 = brentSolver0.solve((-3222.294379211836), 30.715851, 0.03783)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# endpoints do not specify an interval: [\u221E, -1,707.463]
brentSolver0.solve(Double.POSITIVE_INFINITY, (-1707.4632004209461))

# Test 14532
# --- translated method: test14532 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), Double.POSITIVE_INFINITY, 6.002061458699101E-6)

# Test 14911
# --- translated method: test14911 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray0[4] = (-3272.01793746763)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver(polynomialFunction0)
double0 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 0.0, (-1525.306))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-3,272.018, initial=-3,272.018, upper=\uFFFD
brentSolver0.solve((-3272.01793746763), Double.NaN, (-3272.01793746763))

# Test 14100
# --- translated method: test14100 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 440.1559655415671
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(191.39, 1.1504034234051807E12, 440.1559655415671)

# Test 11316
# --- translated method: test11316 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 229.923
doubleArray0[0] = 824.0348167068
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 824.0348167068
doubleArray1[1] = (-341.7642)
doubleArray1[2] = 824.0348167068
doubleArray1[3] = 229.923
doubleArray1[4] = 0.0
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.polynomialDerivative()
double0 = brentSolver0.solve_original(polynomialFunction1, (-3326.86799), 824.0348167068, 400.493386434389)
double1 = (-323.499)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# function values at endpoints do not have different signs.  Endpoints: [0, 1,408.423], Values: [824.035, 643,998,933,336.15]
brentSolver1.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 1408.423)

# Test 8843
# --- translated method: test8843 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray0[4] = (-3272.01793746763)
brentSolver0 = BrentSolver()
polynomialFunction0 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve_original(polynomialFunction0, (-3272.01793746763), 3.207203886912424E-6, (-56.912093375296))
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = PolynomialFunction(doubleArray0)
string0 = polynomialFunction2.toString()
double1 = 1.0E-15
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=2,160.531, initial=0, upper=441.44
brentSolver0.solve(2160.53145, 441.439546525061, 1.0E-15)

# Test 7106
# --- translated method: test7106 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[6] = (-3222.294379211836)
doubleArray0[3] = 0.0
doubleArray0[4] = 709.07303
doubleArray0[5] = 1725.688975513
doubleArray0[6] = 0.0
doubleArray0[7] = (-75.28385459407771)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.add(polynomialFunction1)
double0 = brentSolver0.solve((-3222.294379211836), 2873.412400052637, 462.189966382)
double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=1,725.689, initial=-75.284, upper=-75.284
brentSolver0.solve(1725.688975513, (-75.28385459407771), (-75.28385459407771))

# Test 5879
# --- translated method: test5879 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[6] = 0.0
doubleArray0[3] = 0.0
doubleArray0[4] = 709.07303
doubleArray0[5] = 1725.688975513
doubleArray0[6] = 0.0
doubleArray0[7] = (-97.91219677933479)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.add(polynomialFunction1)
polynomialFunction5 = polynomialFunction1.add(polynomialFunction3)
double0 = brentSolver0.solve(0.0, 1725.688975513, 462.189966382)
double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=1,725.689, initial=180,884,781.772, upper=0
brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1725.688975513, 0.0, 1.8088478177150574E8)

# Test 5767
# --- translated method: test5767 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = (-3272.01793746763)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))

# Test 5703
# --- translated method: test5703 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 1.0E-15
doubleArray0[1] = 1.0E-15
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162))
double1 = polynomialFunction1.value((-79.162))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=0, upper=0
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, 1.0E-6, 1.0E-15)

# Test 5211
# --- translated method: test5211 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
double0 = 441.439546525061
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
doubleArray1[0] = 259.08838858
doubleArray1[1] = (-155.5937908484366)
doubleArray1[2] = 0.0
doubleArray1[3] = 0.0
doubleArray1[4] = 441.439546525061
doubleArray1[5] = (-3272.01793746763)
doubleArray1[6] = (-101.05907)
polynomialFunction0 = PolynomialFunction(doubleArray1)
polynomialFunction1 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver(polynomialFunction1)
polynomialFunction2 = PolynomialFunction(doubleArray1)
polynomialFunction3 = polynomialFunction1.polynomialDerivative()
polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction3)
polynomialFunction5 = polynomialFunction1.add(polynomialFunction0)
int0 = (-1)
int1 = (-1)
brentSolver0.setMaximalIterationCount((-1))
# Declared exception: org.apache.commons.math.MaxIterationsExceededException
# Maximal number of iterations (-1) exceeded
brentSolver0.solve(15.06860635110799, 441.439546525061, 259.08838858)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4731
# --- translated method: test4731 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
polynomialFunction3 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction3)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.multiply(polynomialFunction2)
polynomialFunction6 = PolynomialFunction(doubleArray0)
polynomialFunction7 = polynomialFunction4.polynomialDerivative()
polynomialFunction8 = PolynomialFunction(doubleArray0)
polynomialFunction9 = polynomialFunction8.multiply(polynomialFunction0)
polynomialFunction10 = polynomialFunction5.add(polynomialFunction9)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver1.solve(462.189966382, 1230.311176319, 672.304)

# Test 4582
# --- translated method: test4582 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 1.0E-15
double0 = Double.NaN
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
double1 = (-101.05907)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
double2 = (-1.1504034418304932E12)
double3 = brentSolver0.solve_original(polynomialFunction0, (-1.1504034418304932E12), 1.0E-15, (-79.162))
double4 = polynomialFunction1.value((-79.162))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=\uFFFD, initial=0, upper=0
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), Double.NaN, 1.0E-6, 1.0E-15)

# Test 4538
# --- translated method: test4538 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
polynomialFunction3 = polynomialFunction0.add(polynomialFunction1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-1.2157217234344392E-6), 1725.688975513, 709.07303)

# Test 3378
# --- translated method: test3378 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = Double.POSITIVE_INFINITY
doubleArray0[4] = 709.07303
doubleArray0[5] = 1725.688975513
doubleArray0[6] = 0.0
doubleArray0[7] = (-101.05907)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = (-101.05907)
doubleArray1[4] = 0.0
doubleArray1[2] = (-101.05907)
doubleArray1[3] = (-3222.294379211836)
doubleArray1[4] = 0.0
doubleArray1[5] = Double.NaN
doubleArray1[6] = Double.NaN
doubleArray1[7] = 709.07303
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
polynomialFunction3 = polynomialFunction0.add(polynomialFunction1)
brentSolver0.resetFunctionValueAccuracy()
double0 = brentSolver0.solve((-3222.294379211836), 2868.755400558039, 0.0)
double1 = brentSolver0.solve((-1707.82452393789), 1725.688975513)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# endpoints do not specify an interval: [1,725.689, -1,707.825]
brentSolver0.solve(1725.688975513, (-1707.82452393789))

# Test 3320
# --- translated method: test3320 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 259.08838858
doubleArray0[5] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))

# Test 3171
# --- translated method: test3171 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
doubleArray0[3] = Double.POSITIVE_INFINITY
doubleArray0[4] = 709.07303
double0 = 1725.688975513
doubleArray0[5] = 1725.688975513
double1 = 0.0
doubleArray0[6] = 0.0
doubleArray0[7] = (-101.05907)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
doubleArray1 = JArrayJObject((8), JClass("JDouble"))
doubleArray1[0] = (-101.05907)
doubleArray1[4] = 0.0
doubleArray1[3] = (-3222.294379211836)
doubleArray1[4] = 0.0
doubleArray1[6] = Double.NaN
doubleArray1[7] = 709.07303
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.add(polynomialFunction1)
brentSolver0.setMaximalIterationCount((-1))
double2 = 462.189966382
# Declared exception: org.apache.commons.math.MaxIterationsExceededException
# Maximal number of iterations (-1) exceeded
brentSolver0.solve((-3222.294379211836), 2868.755400558039, 462.189966382)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1919
# --- translated method: test1919 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 24.464245139938296
doubleArray0[1] = Double.NaN
doubleArray0[2] = (-3222.294379211836)
double0 = Double.POSITIVE_INFINITY
doubleArray0[3] = Double.POSITIVE_INFINITY
doubleArray0[4] = Double.POSITIVE_INFINITY
doubleArray0[5] = 1725.688975513
doubleArray0[3] = 0.0
doubleArray0[7] = (-101.05907)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
doubleArray1 = JArrayJObject((1), JClass("JDouble"))
doubleArray1[0] = 0.0
polynomialFunction1 = PolynomialFunction(doubleArray1)
double1 = brentSolver0.solve_original(polynomialFunction0, (-101.05907), 1725.688975513, 0.5)
double2 = 24.464245139938296
double3 = polynomialFunction1.value(0.5)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=24.464, initial=24.464, upper=\uFFFD
brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 24.464245139938296, Double.NaN, 24.464245139938296)

# Test 12785
# --- translated method: test12785 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(191.39, 1.150403423406084E12, 441.439546525061)

# Test 58
# --- translated method: test58 ---
brentSolver0 = BrentSolver()
univariateRealFunction0 = None
brentSolver0.setFunctionValueAccuracy((-1.0))
brentSolver0.setAbsoluteAccuracy((-1391.18))
brentSolver0.defaultFunctionValueAccuracy = (-1774.605)
brentSolver0.functionValueAccuracy = 0.0
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-1,391.18, initial=0, upper=0
brentSolver0.solve(JObject(None, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1391.18), 0.0, 0.0)

# Test 4
# --- translated method: test4 ---
brentSolver0 = BrentSolver()
double0 = 0.0
brentSolver0.resetFunctionValueAccuracy()
double1 = 1671.4327808404885
brentSolver0.setResult(0.0, 5024)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=1,671.433, upper=0
brentSolver0.solve(0.0, 0.0, 1671.4327808404885)

# Test 1515
# --- translated method: test1515 ---
brentSolver0 = BrentSolver()
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=1,312, initial=1,312, upper=1,312
brentSolver0.solve(1312.0, 1312.0, 1312.0)

# Test 22618
# --- translated method: test22618 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
brentSolver0.functionValue = 2.000001430797577
polynomialFunction4 = polynomialFunction2.subtract(polynomialFunction0)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunction5 = polynomialFunction2.multiply(polynomialFunction0)
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction6 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 21842
# --- translated method: test21842 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction2.add(polynomialFunction0)
double0 = polynomialFunction2.value((-499.29787962399))
double1 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction2
polynomialFunctionArray0[1] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction4 = polynomialFunction2.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction2.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 21731
# --- translated method: test21731 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[3] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 19533
# --- translated method: test19533 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = polynomialFunction2.value((-499.29787962399))
double1 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction2
polynomialFunctionArray0[1] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction2.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 19457
# --- translated method: test19457 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 18263
# --- translated method: test18263 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction2.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction4 = polynomialFunction2.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 12173
# --- translated method: test12173 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 17483
# --- translated method: test17483 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction2
polynomialFunctionArray0[1] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction2.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 16972
# --- translated method: test16972 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
brentSolver0.functionValue = (-499.29787962399)
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 1.5)

# Test 22179
# --- translated method: test22179 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
brentSolver0.functionValue = 2.000001430797577
polynomialFunction4 = polynomialFunction2.polynomialDerivative()
polynomialFunction5 = polynomialFunction2.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction2)
polynomialFunction7 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 21900
# --- translated method: test21900 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction0)
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction5 = polynomialFunction0.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction7 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 21632
# --- translated method: test21632 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction6 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 19919
# --- translated method: test19919 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction1.add(polynomialFunction3)
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction5 = polynomialFunction2.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.polynomialDerivative()
polynomialFunction7 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 17987
# --- translated method: test17987 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction2.subtract(polynomialFunction3)
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction5 = polynomialFunction2.polynomialDerivative()
double1 = polynomialFunction2.value(105.6)
polynomialFunction6 = polynomialFunction0.polynomialDerivative()
polynomialFunction7 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction8 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 14779
# --- translated method: test14779 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction1.add(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-6, 470.12062, 1.5)

# Test 22102
# --- translated method: test22102 ---
brentSolver0 = BrentSolver()
brentSolver0.clearResult()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-328.24977891)
brentSolver0.resetFunctionValueAccuracy()
double0 = 0.0
doubleArray0[1] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
double1 = brentSolver0.solve_original(polynomialFunction0, (-5.458755973084584E-10), 14.0024, 0.0)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-328.25, initial=9.335, upper=-1
brentSolver0.solve((-328.24977891), (-1.0), 9.334933276927947)

# Test 20840
# --- translated method: test20840 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 1983.62
doubleArray0[1] = (-824.9167747)
double0 = 1.0E-14
doubleArray0[2] = 1.0E-14
double1 = (-1870.3125808479324)
doubleArray0[3] = (-1870.3125808479324)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction1)
brentSolver0 = BrentSolver(polynomialFunction0)
double2 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747))
double3 = 2369.737909727204
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=2,369.738, initial=4,503.735, upper=0
brentSolver0.solve(2369.737909727204, 1.0E-14, 4503.735)

# Test 20404
# --- translated method: test20404 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = 2.8615869650155006E-6
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction3 = PolynomialFunction(doubleArray1)
polynomialFunction4 = polynomialFunction3.polynomialDerivative()
polynomialFunction5 = JObject(polynomialFunction3.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
polynomialFunction6 = polynomialFunction0.subtract(polynomialFunction5)
string0 = polynomialFunction3.toString()
double0 = brentSolver0.solve_original(polynomialFunction3, (-1255.034109219), 1.0E-15, 0.0)
brentSolver0.setRelativeAccuracy(2.0000028615951537)
polynomialFunction7 = polynomialFunction4.polynomialDerivative()
polynomialFunction8 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
brentSolver0.solve(1.0E-15, 2500.0, 5.00000000069889E-7)

# Test 20051
# --- translated method: test20051 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 1983.62
doubleArray0[1] = (-824.9167747)
doubleArray0[2] = 1.0E-14
doubleArray0[3] = (-1870.3125808479324)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction1)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=4,503.735, initial=-686.4, upper=-0
brentSolver0.solve(4503.735, (-1.528492908062544E-9), (-686.4))

# Test 20038
# --- translated method: test20038 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 1983.62
doubleArray0[1] = (-824.9167747)
doubleArray0[2] = 1.0E-14
doubleArray0[3] = (-1870.3125808479324)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction1)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve_original(polynomialFunction0, (-1870.3125808479324), 1.0E-14, (-824.9167747))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=2,628.623, initial=1,008.732, upper=1,983.62
brentSolver0.solve(2628.623087, 1983.62, 1008.732)

# Test 19117
# --- translated method: test19117 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = 2.8615869650155006E-6
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction1.derivative()
string0 = polynomialFunction1.toString()
double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0)
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
brentSolver0.solve(1.0E-15, 2500.0, 5.00000000069889E-7)

# Test 22083
# --- translated method: test22083 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = (-491.9069243827798)
doubleArray0[1] = (-316.636)
doubleArray0[2] = 1.0
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(2)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[0] = polynomialFunction0
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 1.0
doubleArray1[1] = (-316.636)
doubleArray1[2] = (-316.636)
doubleArray1[3] = 1.0
doubleArray1[4] = (-491.9069243827798)
doubleArray1[5] = (-316.636)
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunctionArray0[1] = polynomialFunction1
polynomialSplineFunction0 = PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0)
polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative()
brentSolver0 = BrentSolver(polynomialSplineFunction1)
# Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
# Argument 5,320.637 outside domain [-491.907 ; 1]
brentSolver0.solve((-316.636), 5320.63728, (-14.676662723783558))
} catch(Throwable t) {
verifyOracleException(t)

# Test 21922
# --- translated method: test21922 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = (-491.9069243827798)
doubleArray0[1] = (-316.636)
doubleArray0[2] = 1.0
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(2)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[0] = polynomialFunction0
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 1.0
doubleArray1[1] = (-316.636)
doubleArray1[2] = (-491.9069243827798)
doubleArray1[3] = 1.0
doubleArray1[4] = (-491.9069243827798)
doubleArray1[5] = (-316.636)
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunctionArray0[1] = polynomialFunction1
polynomialSplineFunction0 = PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0)
polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative()
brentSolver0 = BrentSolver(polynomialSplineFunction1)
# Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
# Argument 5,320.637 outside domain [-491.907 ; 1]
brentSolver0.solve((-316.636), 5320.63728, 1.0E-14)
} catch(Throwable t) {
verifyOracleException(t)

# Test 20575
# --- translated method: test20575 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = (-491.9069243827798)
doubleArray0[1] = (-316.636)
doubleArray0[2] = 1.0
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(2)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[0] = polynomialFunction0
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 1.0
doubleArray1[1] = (-316.636)
doubleArray1[2] = (-316.636)
doubleArray1[3] = 1.0
doubleArray1[4] = (-491.9069243827798)
doubleArray1[5] = (-316.636)
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunctionArray0[1] = polynomialFunction1
polynomialSplineFunction0 = PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction1)
polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative()
brentSolver0 = BrentSolver(polynomialSplineFunction1)
double0 = 1.0E-14
# Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
# Argument 5,320.637 outside domain [-491.907 ; 1]
brentSolver0.solve((-316.636), 5320.63728, 1.0E-14)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9792
# --- translated method: test9792 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = (-491.9069243827798)
doubleArray0[1] = (-316.636)
doubleArray0[2] = 1.0
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(2)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[0] = polynomialFunction0
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 1.0
doubleArray1[1] = (-316.636)
doubleArray1[2] = (-316.636)
doubleArray1[3] = 1.0
doubleArray1[4] = (-491.9069243827798)
doubleArray1[5] = (-316.636)
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunctionArray0[1] = polynomialFunction1
polynomialSplineFunction0 = PolynomialSplineFunction(doubleArray0, polynomialFunctionArray0)
polynomialSplineFunction1 = polynomialSplineFunction0.polynomialSplineDerivative()
brentSolver0 = BrentSolver(polynomialSplineFunction1)
# Declared exception: org.apache.commons.math.ArgumentOutsideDomainException
# Argument 5,320.637 outside domain [-491.907 ; 1]
brentSolver0.solve((-316.636), 5320.63728, 1.0E-14)
} catch(Throwable t) {
verifyOracleException(t)

# Test 21970
# --- translated method: test21970 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = 105.68281503891971
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
univariateRealFunction0 = polynomialFunction1.derivative()
double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1)
double1 = brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7)
brentSolver1 = BrentSolver()
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5)

# Test 17787
# --- translated method: test17787 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray1)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
brentSolver0.functionValueAccuracy = 2.0000028615951537
univariateRealFunction0 = polynomialFunction1.derivative()
double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1)
double1 = brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7)
brentSolver1 = BrentSolver()
double2 = brentSolver1.solve(univariateRealFunction0, 1.5679072816348976E-5, 6020.600042709376, 562.6130329736707)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5)

# Test 10663
# --- translated method: test10663 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray1)
double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1)
double1 = brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2707.1), 2.8615869650155006E-6, 0.0)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=1, upper=0
brentSolver0.solve(2.8615869650155006E-6, 0.0, 1.0)

# Test 21547
# --- translated method: test21547 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-3600.711347), 1.0E-14, (-2058.06222))

# Test 17023
# --- translated method: test17023 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(441.439546525061, 1825.2543042142743, 1809.893391851107)

# Test 16732
# --- translated method: test16732 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-14, 441.439546525061, 0.4375749999999998)

# Test 20096
# --- translated method: test20096 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction2.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
polynomialFunction5 = polynomialFunction4.polynomialDerivative()
polynomialFunction6 = polynomialFunction0.add(polynomialFunction5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-499.29787962399), 441.439546525061, 56.2806517439308)

# Test 16360
# --- translated method: test16360 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1207.356729474844), 441.439546525061, (-767.289845208541))

# Test 11628
# --- translated method: test11628 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction2
brentSolver0.functionValue = 2.000001430797577
polynomialFunctionArray0[3] = polynomialFunction2
polynomialFunctionArray0[4] = polynomialFunction0
polynomialFunctionArray0[5] = polynomialFunction0
polynomialFunctionArray0[6] = polynomialFunction0
brentSolver0.resultComputed = True
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-848.108, initial=2, upper=0
brentSolver0.solve((-848.10840965), 0.0, 2.000001430797577)

# Test 11423
# --- translated method: test11423 ---
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver()
brentSolver1.resetFunctionValueAccuracy()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-2249.984584383762)
doubleArray0[1] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0.setAbsoluteAccuracy((-1538.68755913))
double0 = 1.4999990000000036
double1 = brentSolver1.solve_original(polynomialFunction0, 0.0, 1.4999990000000036, 5.956460842655763E-6)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
double2 = (-2707.1)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=0, initial=-1,612.653, upper=-1,255.034
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, (-1255.034109219), (-1612.6530520862498))

# Test 4676
# --- translated method: test4676 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = (-2.156271594970473E-9)
doubleArray0[1] = (-397.0)
doubleArray0[2] = 251.0
doubleArray0[3] = 0.0
doubleArray0[4] = (-2090.593855786886)
doubleArray0[5] = (-1305.7887)
doubleArray0[6] = (-2.9294871867009204E-12)
doubleArray0[7] = (-2024.5253545)
doubleArray0[8] = (-138.31)
polynomialFunction0 = PolynomialFunction(doubleArray0)
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = (-2090.593855786886)
doubleArray1[1] = (-138.31)
doubleArray1[2] = (-138.31)
doubleArray1[3] = (-2.9294871867009204E-12)
doubleArray1[4] = (-138.31)
polynomialFunction1 = PolynomialFunction(doubleArray1)
double0 = polynomialFunction1.value((-1305.7887))
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.subtract(polynomialFunction1)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-2024.5253545), 0.0, (-2.9294871867009204E-12))

# Test 4078
# --- translated method: test4078 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
doubleArray1 = JArrayJObject((5), JClass("JDouble"))
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray1)
double0 = brentSolver0.solve_original(polynomialFunction1, (-1255.034109219), 1.0E-15, 0.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray1, doubleArray1)
double1 = brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2707.1), 2.8615869650155006E-6, 5.00000000069889E-7)
brentSolver1 = BrentSolver()
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-2,707.1, initial=0, upper=-0
brentSolver1.solve((-2707.1), (-4.501565305353689E-12), 2.2892761230686176E-5)

# Test 4050
# --- translated method: test4050 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-14, 441.439546525061, 2.0)

# Test 2646
# --- translated method: test2646 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = polynomialFunction0.value((-857.3333649))
double1 = (-3654.8694772)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-3,654.869, initial=441.44, upper=-3,654.869
brentSolver0.solve((-3654.8694772), (-3654.8694772), 441.439546525061)

# Test 1573
# --- translated method: test1573 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction0.subtract(polynomialFunction2)
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
double0 = (-2301.70606283283)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=2,125.442, initial=-2,730.651, upper=3,057.675
brentSolver0.solve(2125.442, 3057.6753614955273, (-2730.65089410048))

# Test 1286
# --- translated method: test1286 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
brentSolver0.resetFunctionValueAccuracy()
polynomialFunction1 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve_original(polynomialFunction0, 0.0, 14.0024, 2.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 5.00000000069889E-7, 1.0E-14)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-0, initial=1,051.148, upper=0.5
brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-5.458755973084584E-10), 0.5, 1051.1477828133459)

# Test 1193
# --- translated method: test1193 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = brentSolver0.solve((-2301.70606283283), 0.0, (-499.29787962399))
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-499.298, initial=441.44, upper=0
brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-499.29787962399), 0.0, 441.439546525061)

# Test 980
# --- translated method: test980 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-328.24977891)
brentSolver0.resetFunctionValueAccuracy()
double0 = 0.0
doubleArray0[1] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
double1 = brentSolver0.solve_original(polynomialFunction0, (-5.458755973084584E-10), 14.0024, 0.0)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-328.25, initial=-328.25, upper=0
brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-328.24977891), 0.0, (-328.24977891))

# Test 872
# --- translated method: test872 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver1 = BrentSolver(polynomialFunction1)
brentSolver1.resetRelativeAccuracy()
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
polynomialFunction3 = polynomialFunction0.polynomialDerivative()
polynomialFunction4 = polynomialFunction3.add(polynomialFunction1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver1.solve((-848.10840965), 477.81425777, 4.071961697405058E-6)

# Test 858
# --- translated method: test858 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0)
univariateRealFunction0 = polynomialFunction1.derivative()
brentSolver0.resetRelativeAccuracy()
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction2.add(polynomialFunction3)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=441.44, initial=2, upper=1,095.061
brentSolver0.solve(441.439546525061, 1095.061120643481, 2.0)

# Test 843
# --- translated method: test843 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0)
univariateRealFunction0 = polynomialFunction1.derivative()
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunctionArray0[1] = polynomialFunction0
polynomialFunctionArray0[2] = polynomialFunction2
polynomialFunctionArray0[3] = polynomialFunction0
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=441.44, initial=136.59, upper=441.44
brentSolver0.solve(441.439546525061, 441.439546525061, 136.59)

# Test 97
# --- translated method: test97 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-328.24977891)
brentSolver0.resetFunctionValueAccuracy()
double0 = 0.0
doubleArray0[1] = 0.0
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
double1 = (-1811.6709168471)
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=-328.25, initial=-328.25, upper=-1,811.671
brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-328.24977891), (-1811.6709168471), (-328.24977891))

# Test 9263
# --- translated method: test9263 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(441.439546525061, 1834.8766, 1809.893391851107)

# Test 3
# --- translated method: test3 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
double0 = polynomialFunction0.value((-2179.271))
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction4 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(1.0E-15, 441.439546525061, 3.8344996890773957)

# Test 5144
# --- translated method: test5144 ---
brentSolver0 = BrentSolver()
# Undeclared exception: org.apache.commons.math.MathRuntimeException$4
# invalid interval, initial value parameters:  lower=1.088, initial=1.088, upper=1.088
brentSolver0.solve(1.0876371931, 1.0876371931, 1.0876371931)

# Test 27803
# --- translated method: test27803 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
univariateRealFunction1 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction1)
brentSolver0.functionValueAccuracy = 1.9241660255661967E-6
brentSolver0.setAbsoluteAccuracy((-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313)

# Test 25860
# --- translated method: test25860 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver0 = BrentSolver(polynomialFunction1)
polynomialFunction2 = polynomialFunction1.negate()
brentSolver0.functionValueAccuracy = 1.9241660255661967E-6
brentSolver0.setAbsoluteAccuracy((-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313)

# Test 24639
# --- translated method: test24639 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0.functionValueAccuracy = 1.9241660255661967E-6
brentSolver0.setAbsoluteAccuracy((-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313)

# Test 23118
# --- translated method: test23118 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver0 = BrentSolver(polynomialFunction1)
string0 = polynomialFunction1.toString()
brentSolver0.functionValueAccuracy = 1.9241660255661967E-6
brentSolver0.setAbsoluteAccuracy((-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313)

# Test 21609
# --- translated method: test21609 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
brentSolver0.functionValueAccuracy = 1.9241660255661967E-6
brentSolver0.setAbsoluteAccuracy((-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve(4.562182425155062E-7, 441.439546525061, 3.8345013192832313)

# Test 25487
# --- translated method: test25487 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0)
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver0.setAbsoluteAccuracy(441.439546525061)
string0 = polynomialFunction0.toString()
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.246896380987), 443.606, 0.0)
double1 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
brentSolver0.solve((-8.82879093050122E-4), 441.439546525061, 198.28482943)
