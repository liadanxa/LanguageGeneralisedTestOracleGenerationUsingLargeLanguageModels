# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_59\FailingTests.java

from java.io import File
from java.io import Reader
from java.io import Writer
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
from java.nio import CharBuffer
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
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.stream import IntStream
from org.apache.commons.lang.text import StrBuilder
from org.apache.commons.lang.text import StrMatcher
from org.apache.commons.lang.text import StrTokenizer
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

# Test 9939
# --- translated method: test9939 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = strBuilder0.replaceAll("", "nPED")
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '}')

# Test 8441
# --- translated method: test8441 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 7602
# --- translated method: test7602 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = StrBuilder((-5438))
strBuilder6 = strBuilder4.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), (-5438), '@')
strBuilder7 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder8 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 7468
# --- translated method: test7468 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '^')

# Test 12521
# --- translated method: test12521 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 12316
# --- translated method: test12316 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("", "")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder6.appendFixedWidthPadRight(JObject(strMatcher0, JClass("java.lang.Object")), 32, '*')

# Test 12226
# --- translated method: test12226 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = StrBuilder("")
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-')
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object1 = Object()
strBuilder4 = StrBuilder(5)
object2 = strBuilder_StrBuilderTokenizer0.clone()
object3 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(object3, 1, '~')

# Test 11651
# --- translated method: test11651 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
strBuilder4 = StrBuilder(48)
strBuilder_StrBuilderTokenizer2 = JObject(strBuilder_StrBuilderTokenizer1.clone(), JClass("StrBuilderTokenizer"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer2, JClass("java.lang.Object")), 27, '~')

# Test 11531
# --- translated method: test11531 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 11505
# --- translated method: test11505 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 5038
# --- translated method: test5038 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 6140
# --- translated method: test6140 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 11623
# --- translated method: test11623 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder(2662)
strBuilder3 = strBuilder2.appendFixedWidthPadRight_original(strBuilder0, 27, 'O')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
strBuilder0.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 82, 'O')

# Test 12434
# --- translated method: test12434 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder6 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 27, 'H')

# Test 11342
# --- translated method: test11342 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject("user.timezone", JClass("java.lang.Object")), 5, 'B')

# Test 1841
# --- translated method: test1841 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(2, 2, '\u001D')
charArray0 = new char[9]
charArray0[0] = '\u001D'
charArray0[1] = '\u001D'
charArray0[2] = '\u001D'
charArray0[3] = '\u001D'
charArray0[4] = '\u001D'
charArray0[5] = '\u001D'
charArray0[6] = '\u001D'
charArray0[7] = '\u001D'
charArray0[8] = '\u001D'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder2 = StrBuilder(0)
strBuilder3 = strBuilder1.appendFixedWidthPadRight(0, 28, '\u001D')
boolean0 = strBuilder2.contains("`fC+Dq`vUc2B`!%wS")
object0 = Object()
strBuilder4 = StrBuilder(0)
strBuilder5 = strBuilder1.deleteFirst("*@:+S/_t^")
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
strBuilder3.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 57, 'I')

# Test 1723
# --- translated method: test1723 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
charArray0 = new char[3]
charArray0[0] = '='
charArray0[1] = '='
charArray0[2] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder(27)
strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';')
boolean0 = strBuilder5.contains("*@:+S/_t^")
object0 = Object()
strBuilder6 = StrBuilder((-1796))
strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder5.appendFixedWidthPadRight(JObject(strBuilder6, JClass("java.lang.Object")), 10, '<')

# Test 1017
# --- translated method: test1017 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
strBuilder4 = strBuilder3.appendNull()
strBuilder5 = strBuilder4.append(JLong(10))
strBuilder6 = strBuilder5.trim()
strBuilder7 = strBuilder2.append('2')
string0 = strBuilder5.toString()
strBuilder8 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrMatcher")
boolean0 = strBuilder4.contains("org.apache.commons.lang.text.StrMatcher")
object0 = Object()
strBuilder9 = StrBuilder("9)M>]&`")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder9, JClass("java.lang.Object")), 34, 'C')

# Test 15924
# --- translated method: test15924 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[7]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder(1)
strBuilder5 = strBuilder4.deleteAll("DMG*<uGh)jmI")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
object1 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(object1, 3, 'y')

# Test 15905
# --- translated method: test15905 ---
strBuilder0 = StrBuilder("")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
object0 = Object()
strBuilder3 = StrBuilder()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer1, JClass("java.lang.Object")), 50, '`')

# Test 15620
# --- translated method: test15620 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder4 = StrBuilder(528)
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I')
int0 = strBuilder2.length()
object2 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 391, 'I')

# Test 15613
# --- translated method: test15613 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
strBuilder5 = strBuilder0.appendFixedWidthPadRight(88, 1, 'e')
object0 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(object0, 3, '8')

# Test 15532
# --- translated method: test15532 ---
strBuilder0 = StrBuilder()
object0 = Object()
strBuilder1 = StrBuilder(47)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder1, JClass("java.lang.Object")), 47, 'w')

# Test 15485
# --- translated method: test15485 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-2958), (-2958), '^')
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-729), 20, '^')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder3 = StrBuilder(9)
strBuilder4 = StrBuilder("Invalid length: ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 20, 'G')

# Test 15374
# --- translated method: test15374 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = StrBuilder("Ru/")
strBuilder2 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strBuilder3 = strBuilder2.appendFixedWidthPadRight(2377, 4, '>')
object0 = Object()
strBuilder4 = StrBuilder("Ru/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(JObject(strBuilder3, JClass("java.lang.Object")), 4, '>')

# Test 15331
# --- translated method: test15331 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
object0 = Object()
charArray1 = new char[7]
charArray1[0] = 'I'
charArray1[1] = 'I'
charArray1[2] = 'I'
charArray1[3] = 'I'
charArray1[4] = 'I'
charArray1[5] = 'I'
charArray1[6] = ' '
strBuilder_StrBuilderTokenizer2 = JObject(strBuilder_StrBuilderTokenizer1.clone(), JClass("StrBuilderTokenizer"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer2, JClass("java.lang.Object")), 1, 'I')

# Test 15120
# --- translated method: test15120 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
charArray1 = new char[7]
charArray1[0] = 'I'
charArray1[1] = 'I'
charArray1[2] = 'I'
charArray1[3] = 'I'
strBuilder5 = StrBuilder("")
strBuilder6 = strBuilder4.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), (-416), 'I')
int0 = strBuilder6.length()
object2 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 15, 'I')

# Test 15107
# --- translated method: test15107 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder4 = StrBuilder(528)
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I')
int0 = strBuilder2.length()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 391, 'I')

# Test 14904
# --- translated method: test14904 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder3 = strBuilder2.appendFixedWidthPadLeft(JObject(strBuilder0, JClass("java.lang.Object")), 3, 'I')
strBuilder1.size = 1
strBuilder4 = StrBuilder("")
strBuilder5 = StrBuilder(1)
strBuilder6 = strBuilder5.deleteAll("DMG*<uGhg)jmI>")
strBuilder7 = strBuilder6.deleteFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
object1 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(object1, 3, 'y')

# Test 14898
# --- translated method: test14898 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder(1)
strBuilder5 = strBuilder4.deleteAll("DMG*<uGh)jmI")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
object1 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(object1, 3, 'y')

# Test 14582
# --- translated method: test14582 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
charArray0 = new char[6]
charArray0[0] = 'I'
charArray0[1] = 'I'
charArray0[2] = 'I'
charArray0[3] = 'I'
charArray0[4] = 'I'
charArray0[5] = 'I'
strBuilder2 = strBuilder1.append(charArray0, 3, 3)
strBuilder1.size = 1
strBuilder3 = StrBuilder("")
strBuilder4 = StrBuilder(1)
strBuilder5 = strBuilder4.deleteAll("DMG*<uGhg)jmI>")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
object1 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(object1, 3, 'y')

# Test 15880
# --- translated method: test15880 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[15]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder()
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 15661
# --- translated method: test15661 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder3.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
strBuilder4 = strBuilder2.append((JFloat(-1507.9)))
strBuilder5 = StrBuilder(48)
strBuilder6 = StrBuilder(2424)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(15, 15, '\u0018')

# Test 14655
# --- translated method: test14655 ---
strBuilder0 = StrBuilder("")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 32, 'g')

# Test 15814
# --- translated method: test15814 ---
strBuilder0 = StrBuilder(5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject("user.timezone", JClass("java.lang.Object")), 5, 'B')

# Test 895
# --- translated method: test895 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = '\\'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(3648)
strBuilder6 = strBuilder4.appendFixedWidthPadRight(3648, 39, 'X')
object0 = Object()
strBuilder7 = StrBuilder(3648)
strBuilder8 = StrBuilder(39)
strBuilder9 = strBuilder8.deleteFirst("org.apache.commons.lang.SystemUtils")
strBuilder10 = strBuilder6.trim()
strBuilder11 = StrBuilder("org.apache.commons.lang.SystemUtils")
strBuilder12 = StrBuilder("org.apache.commons.lang.SystemUtils")
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
strBuilder12.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 39, ';')

# Test 30
# --- translated method: test30 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 15
# --- translated method: test15 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = strBuilder0.replaceAll("", "nPED")
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '}')

# Test 59521
# --- translated method: test59521 ---
strBuilder0 = StrBuilder(5)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder(1735)
strBuilder2 = strBuilder1.appendFixedWidthPadRight_original(strBuilder0, (-1172), '_')
strBuilder3 = StrBuilder(9)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder3, JClass("java.lang.Object")), 39, '3')

# Test 59490
# --- translated method: test59490 ---
strBuilder0 = StrBuilder(5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject("user.timezone", JClass("java.lang.Object")), 5, 'B')

# Test 59454
# --- translated method: test59454 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append((JFloat(-1139.0)))
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(object0, 1, 'c')

# Test 59380
# --- translated method: test59380 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = StrBuilder()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 59377
# --- translated method: test59377 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
charArray0 = new char[3]
charArray0[0] = '='
charArray0[1] = '='
charArray0[2] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder(27)
strBuilder5 = strBuilder4.appendPadding(48, '=')
strBuilder6 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';')
boolean0 = strBuilder6.contains("*@:+S/_t^")
object0 = Object()
strBuilder7 = StrBuilder((-1796))
strBuilder8 = strBuilder7.append("(S_,C:")
strBuilder9 = strBuilder6.deleteFirst("*@:+S/_t^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder6.appendFixedWidthPadRight(JObject(strBuilder7, JClass("java.lang.Object")), 10, '<')

# Test 59355
# --- translated method: test59355 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder2 = StrBuilder(658)
strBuilder3 = strBuilder2.appendFixedWidthPadRight_original(strBuilder1, 2802, '\\')
strBuilder4 = StrBuilder(658)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 6, 'f')

# Test 59134
# --- translated method: test59134 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder()
strBuilder3 = StrBuilder()
strBuilder4 = StrBuilder((-4484))
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(object0, 10, '^')

# Test 58984
# --- translated method: test58984 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(object0, 4, '@')

# Test 58777
# --- translated method: test58777 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder1 = StrBuilder()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(object0, 13, 'u')

# Test 58691
# --- translated method: test58691 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = strBuilder0.appendFixedWidthPadRight_original(object0, (-1), ',')
strBuilder2 = StrBuilder()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 48, 'M')

# Test 51
# --- translated method: test51 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
charArray0 = new char[3]
charArray0[0] = '='
charArray0[1] = '='
charArray0[2] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder(27)
strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';')
boolean0 = strBuilder5.contains("*@:+S/_t^")
object0 = Object()
strBuilder6 = StrBuilder((-1796))
strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder5.appendFixedWidthPadRight(JObject(strBuilder6, JClass("java.lang.Object")), 10, '<')

# Test 6
# --- translated method: test6_dup1 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 3
# --- translated method: test3_dup1 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = strBuilder0.replaceAll("", "nPED")
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '}')

# Test 1525
# --- translated method: test1525 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.deleteFirst('!')
strBuilder3 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strMatcher1 = StrMatcher.stringMatcher("8oe8v")
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher2 = StrMatcher.charSetMatcher(charArray0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder8 = StrBuilder(27)
strBuilder9 = strBuilder6.deleteFirst("StrTokenizer")
strBuilder10 = strBuilder9.trim()
strBuilder11 = strBuilder5.deleteFirst('g')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), 5, 'g')

# Test 2435
# --- translated method: test2435 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 1076
# --- translated method: test1076 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteChar('_')
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer1 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 18
# --- translated method: test18 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("", "")
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder6.appendFixedWidthPadRight(JObject(strMatcher0, JClass("java.lang.Object")), 32, '*')

# Test 423
# --- translated method: test423 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 36
# --- translated method: test36 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 27
# --- translated method: test27 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 45
# --- translated method: test45 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder6 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 27, 'H')

# Test 2497
# --- translated method: test2497 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder2.ensureCapacity(1646)
strBuilder4 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
strBuilder5 = StrBuilder(48)
strBuilder_StrBuilderTokenizer2 = JObject(strBuilder_StrBuilderTokenizer1.clone(), JClass("StrBuilderTokenizer"))
strBuilder6 = strBuilder1.appendFixedWidthPadRight_original(strBuilder_StrBuilderTokenizer1, 406, '`')
strBuilder7 = StrBuilder("%hv69W1][oS$Ix")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(22, 22, '')

# Test 2529
# --- translated method: test2529 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strBuilder4 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder5 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 29, 'y')

# Test 2268
# --- translated method: test2268 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject("user.timezone", JClass("java.lang.Object")), 5, 'B')

# Test 2161
# --- translated method: test2161 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder4 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '^')

# Test 145
# --- translated method: test145 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = 'g'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder2.appendFixedWidthPadRight(32, 10003, '')
strBuilder7 = strBuilder5.append(32)
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
strBuilder5.appendFixedWidthPadRight(JObject(None, JClass("java.lang.Object")), 32, '\\')

# Test 51
# --- translated method: test51_dup1 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
charArray0 = new char[3]
charArray0[0] = '='
charArray0[1] = '='
charArray0[2] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder(27)
strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';')
boolean0 = strBuilder5.contains("*@:+S/_t^")
object0 = Object()
strBuilder6 = StrBuilder((-1796))
strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder5.appendFixedWidthPadRight(JObject(strBuilder6, JClass("java.lang.Object")), 10, '<')

# Test 30
# --- translated method: test30_dup1 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 6
# --- translated method: test6_dup2 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 3
# --- translated method: test3_dup2 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = strBuilder0.replaceAll("", "nPED")
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '}')

# Test 2690
# --- translated method: test2690 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.replaceAll("7>G", "('(,LxG(u")
strBuilder2 = strBuilder1.setNullText("7>G")
strBuilder3 = strBuilder2.append(JFloat(0.0))
strTokenizer0 = strBuilder3.asTokenizer()
strBuilder4 = StrBuilder("O!rEBMy?8+V2Z'P")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("7>G", 1200, 'u')
strBuilder6 = strBuilder5.appendNewLine()
string0 = strBuilder5.rightString(1212)
strBuilder7 = StrBuilder()
charArray0 = strBuilder3.toCharArray()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder7.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), 40, 'u')

# Test 2400
# --- translated method: test2400 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = strBuilder0.appendFixedWidthPadRight(115, 115, 'u')
strBuilder2 = strBuilder1.replaceAll("0g#dUz", "0g#dUz")
strBuilder3 = strBuilder0.setNullText("tG:\"@tQc")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder4 = strBuilder0.appendFixedWidthPadRight(115, JInt('u'), 'u')
strBuilder5 = StrBuilder(117)
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(object0, 14, 'u')

# Test 1679
# --- translated method: test1679 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(2495, 22, '&')

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = StrBuilder((-5438))
strBuilder6 = strBuilder4.appendFixedWidthPadRight(JObject(strBuilder5, JClass("java.lang.Object")), (-5438), '@')
strBuilder7 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder8 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 3164
# --- translated method: test3164 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.append(True)
strBuilder3 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.deleteFirst('2')
strBuilder6 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder4.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder7.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder9 = StrBuilder(27)
strBuilder10 = strBuilder7.deleteFirst("StrTokenizer")
strBuilder11 = strBuilder4.replaceAll("", "")
strBuilder12 = strBuilder10.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.appendFixedWidthPadRight(JObject(strBuilder6, JClass("java.lang.Object")), 5, 'g')

# Test 952
# --- translated method: test952 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = StrBuilder("")
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-')
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object1 = Object()
strBuilder4 = StrBuilder(5)
object2 = strBuilder_StrBuilderTokenizer0.clone()
object3 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(object3, 1, '~')

# Test 341
# --- translated method: test341 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = StrBuilder("")
strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-')
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder3.StrBuilderTokenizer()
boolean0 = strBuilder_StrBuilderTokenizer1.isEmptyTokenAsNull()
object0 = Object()
strBuilder4 = StrBuilder(5)
object1 = strBuilder_StrBuilderTokenizer0.clone()
object2 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(object2, 1, '~')

# Test 45
# --- translated method: test45_dup1 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder6 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 27, 'H')

# Test 2013
# --- translated method: test2013 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
object0 = Object()
strBuilder4 = StrBuilder(9997)
strBuilder5 = strBuilder3.replaceAll("", "")
strBuilder6 = strBuilder2.setNullText("java.awt.headless")
strBuilder7 = StrBuilder("")
strBuilder8 = StrBuilder()
strBuilder9 = strBuilder6.appendFixedWidthPadRight_original(strBuilder8, 9997, 'F')
strBuilder10 = StrBuilder("java.awt.headless")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder8.appendFixedWidthPadRight(JObject(strBuilder10, JClass("java.lang.Object")), 4, 'F')

# Test 566
# --- translated method: test566 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
stringArray0 = strBuilder_StrBuilderTokenizer0.getTokenArray()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder4 = StrBuilder(528)
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I')
int0 = strBuilder2.length()
object2 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 391, 'I')

# Test 60
# --- translated method: test60 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder4 = StrBuilder(528)
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I')
int0 = strBuilder2.length()
object2 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 391, 'I')

# Test 63
# --- translated method: test63 ---
strBuilder0 = StrBuilder("java.vendor.url")
strBuilder1 = strBuilder0.deleteFirst('I')
strBuilder1.size = JInt('I')
strBuilder2 = StrBuilder("")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
object1 = Object()
strBuilder4 = StrBuilder(528)
strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I')
int0 = strBuilder2.length()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.appendFixedWidthPadRight(JObject(strBuilder2, JClass("java.lang.Object")), 391, 'I')

# Test 587
# --- translated method: test587 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder1.setNullText("")
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder3, JClass("java.lang.Object")), 32, 'g')

# Test 1820
# --- translated method: test1820 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject("user.timezone", JClass("java.lang.Object")), 5, 'B')

# Test 3375
# --- translated method: test3375 ---
strBuilder0 = StrBuilder()
object0 = Object()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 108, 'Y')
strBuilder2 = strBuilder1.append("[Defects4J_BugReport_Violami=n]", 9, 9)
strBuilder3 = strBuilder0.setNewLineText("Windows 9")
strBuilder4 = strBuilder3.append(9)
strMatcher_CharMatcher0 = CharMatcher('Y')
boolean0 = strBuilder4.contains(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strBuilder5 = strBuilder0.append(strBuilder2, 9, 9)
strBuilder6 = strBuilder5.deleteAll('Q')
boolean1 = strBuilder2.contains('\'')
string0 = strBuilder0.getNewLineText()
strBuilder7 = strBuilder0.append(JObject(strBuilder2, JClass("java.lang.Object")))
object1 = Object()
strBuilder8 = strBuilder1.appendFixedWidthPadRight(JObject(strBuilder7, JClass("java.lang.Object")), 108, '\'')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 1, 'X')

# Test 2578
# --- translated method: test2578 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '^')

# Test 638
# --- translated method: test638 ---
strBuilder0 = StrBuilder(5)
strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-')
strBuilder2 = strBuilder0.trim()
strMatcher0 = StrMatcher.charSetMatcher(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder2.deleteAll(strMatcher0)
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
strBuilder_StrBuilderReader0.mark(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(20, 6, '+')

# Test 51
# --- translated method: test51_dup2 ---
strBuilder0 = StrBuilder(10)
strBuilder1 = StrBuilder(10)
strBuilder2 = strBuilder0.append(JLong(10))
strBuilder3 = strBuilder1.trim()
charArray0 = new char[3]
charArray0[0] = '='
charArray0[1] = '='
charArray0[2] = '\\'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder4 = StrBuilder(27)
strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';')
boolean0 = strBuilder5.contains("*@:+S/_t^")
object0 = Object()
strBuilder6 = StrBuilder((-1796))
strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder5.appendFixedWidthPadRight(JObject(strBuilder6, JClass("java.lang.Object")), 10, '<')

# Test 30
# --- translated method: test30_dup2 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 15
# --- translated method: test15_dup1 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "")
strBuilder5 = strBuilder1.setNullText("")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strBuilder6 = StrBuilder(27)
strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-')
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 32, 'g')

# Test 6
# --- translated method: test6_dup3 ---
strBuilder0 = StrBuilder("java.vm.version")
strBuilder1 = StrBuilder()
string0 = strBuilder1.leftString((-924))
strBuilder2 = strBuilder0.replaceAll("", "java.vm.version")
strBuilder3 = strBuilder2.setNullText("java.vm.version")
strBuilder4 = StrBuilder((-5438))
strBuilder5 = strBuilder0.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), (-5438), '@')
strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
strBuilder7 = strBuilder2.append(strBuilder0, 1, 115)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(1, 10, '/')

# Test 3
# --- translated method: test3_dup3 ---
strBuilder0 = StrBuilder("nPED")
strBuilder1 = StrBuilder("nPED")
strBuilder2 = strBuilder0.replaceAll("", "nPED")
strBuilder3 = strBuilder2.setNullText("nPED")
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#')
string0 = strBuilder2.rightString((-632))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder0, JClass("java.lang.Object")), 1, '}')

# Test 1729
# --- translated method: test1729 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder4 = strBuilder0.appendFixedWidthPadRight(51, 51, 'H')
strBuilder5 = StrBuilder(957)
object0 = strBuilder_StrBuilderTokenizer0.clone()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(object0, 57, 'W')

# Test 2209
# --- translated method: test2209 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher_NoMatcher0 = NoMatcher()
strBuilder_StrBuilderTokenizer1 = strBuilder1.StrBuilderTokenizer()
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strBuilder3.buffer = charArray0
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.appendFixedWidthPadRight(JObject(strBuilder4, JClass("java.lang.Object")), 5, 'g')

# Test 1289
# --- translated method: test1289 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder6 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 27, 'H')

# Test 956
# --- translated method: test956 ---
strBuilder0 = StrBuilder("~")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u001D'), JInt('\u001D'), '\u001D')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder0.replaceAll("~", "~")
strBuilder4 = strBuilder1.setNullText("~")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strMatcher_NoMatcher0 = NoMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher_NoMatcher0)
strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-')
strBuilder6 = StrBuilder(27)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer0, JClass("java.lang.Object")), 27, 'H')

# Test 124
# --- translated method: test124 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
strMatcher_NoMatcher0 = NoMatcher()
strBuilder_StrBuilderTokenizer2 = JObject(strBuilder_StrBuilderTokenizer0.setIgnoredMatcher(strMatcher_NoMatcher0), JClass("StrBuilderTokenizer"))
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
strBuilder4 = StrBuilder(48)
strBuilder_StrBuilderTokenizer3 = JObject(strBuilder_StrBuilderTokenizer1.clone(), JClass("StrBuilderTokenizer"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer3, JClass("java.lang.Object")), 27, '~')

# Test 24
# --- translated method: test24 ---
strBuilder0 = StrBuilder((-1514))
strBuilder1 = StrBuilder("")
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = JObject(strBuilder_StrBuilderTokenizer0.clone(), JClass("StrBuilderTokenizer"))
boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull()
object0 = Object()
strBuilder4 = StrBuilder(48)
strBuilder_StrBuilderTokenizer2 = JObject(strBuilder_StrBuilderTokenizer1.clone(), JClass("StrBuilderTokenizer"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.appendFixedWidthPadRight(JObject(strBuilder_StrBuilderTokenizer2, JClass("java.lang.Object")), 27, '~')

# Test 387
# --- translated method: test387 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer")
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[")
strBuilder_StrBuilderTokenizer0 = strBuilder3.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0)
charArray0 = new char[4]
charArray0[0] = '\\'
charArray0[1] = 'g'
charArray0[2] = '6'
charArray0[3] = '\\'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
strBuilder5 = StrBuilder(27)
strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-')
object0 = Object()
strBuilder7 = StrBuilder(27)
strBuilder8 = strBuilder5.deleteFirst("StrTokenizer")
strBuilder9 = strBuilder8.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder7.appendFixedWidthPadRight(JObject(strMatcher0, JClass("java.lang.Object")), 34, '\\')

# Test 2503
# --- translated method: test2503 ---
strBuilder0 = StrBuilder("-D[")
strBuilder1 = strBuilder0.appendFixedWidthPadRight(JInt('\u000B'), JInt('\u000B'), '\u000B')
strMatcher_NoMatcher0 = NoMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
charArray0 = new char[9]
charArray0[0] = '^'
charArray0[1] = '~'
charArray0[2] = 'g'
charArray0[3] = '='
charArray0[4] = '/'
charArray0[5] = 'T'
charArray0[6] = 'm'
charArray0[7] = 'h'
charArray0[8] = '>'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder2.appendFixedWidthPadRight((-942), 116, '8')
object0 = Object()
strBuilder4 = StrBuilder((-1571))
strBuilder5 = strBuilder2.deleteFirst("")
strBuilder6 = strBuilder5.deleteFirst(strMatcher0)
strBuilder7 = strBuilder4.trim()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder5.appendFixedWidthPadRight(JObject(strMatcher0, JClass("java.lang.Object")), 8, 'h')
