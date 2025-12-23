# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_39\PassingTests.java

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
from java.util import ArrayDeque
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Comparator
from java.util import Date
from java.util import EnumSet
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import Iterator
from java.util import LinkedHashSet
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Locale
from java.util import Map
from java.util import PriorityQueue
from java.util import Random
from java.util import ServiceLoader
from java.util import Set
from java.util import SimpleTimeZone
from java.util import SortedSet
from java.util import Spliterator
from java.util import Stack
from java.util import TimeZone
from java.util import TreeSet
from java.util import Vector
from java.util.function import Consumer
from java.util.function import UnaryOperator
from java.util.stream import Stream
from org.apache.commons.lang3 import StringUtils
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

# Test 1774
# --- translated method: test1774 ---
string0 = "java.vm.name"
string1 = StringUtils.replaceChars("u#/|77up", "file.separator", "BMd,[/X8J#")
int0 = (-1431)
string2 = StringUtils.rightPad("HuKwCCW%1/Bt`Z", (-1431), 'x')
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "fR#Nx0f"
stringArray0[1] = "fR#Nx0f"
stringArray0[2] = "java.vm.name"
stringArray0[3] = "file.separator"
string3 = StringUtils.replaceEach("fR#Nx0f", stringArray0, stringArray0)

# Test 5656
# --- translated method: test5656 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*"
stringArray0[1] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*"
stringArray0[4] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4428
# --- translated method: test4428 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.EMPTY
string1 = "odedeaix"
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "odedeaix"
stringArray0[1] = "odedeaix"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "odedeaix"
stringArray0[5] = ""
stringArray0[6] = "odedeaix"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: odedeaix
StringUtils.replaceEachRepeatedly("odedeaix", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 252
# --- translated method: test252 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[1] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[2] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[3] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[4] = "|n@%JoS\"%TCji=/<M~%"
string0 = StringUtils.replaceEach("|n@%JoS\"%TCji=/<M~%", stringArray0, stringArray0)

# Test 59
# --- translated method: test59_dup1 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), 32)
string1 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), 32, '>')
string2 = StringUtils.upperCase(JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.isWhitespace(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[1] = None
stringArray0[2] = None
stringArray0[3] = ""
string3 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 4191
# --- translated method: test4191 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "x4"
stringArray0[1] = "x4"
stringArray0[2] = "x4"
stringArray0[3] = "x4"
string1 = StringUtils.replaceEach("x4", stringArray0, stringArray0)

# Test 525
# --- translated method: test525 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = "TimeToLive of "
stringArray0[2] = "TimeToLive of "
string0 = StringUtils.replaceEach("org.", stringArray0, stringArray0)

# Test 3696
# --- translated method: test3696 ---
stringArray0 = Locale.getISOLanguages()
string0 = StringUtils.replaceEach("2icalmark", stringArray0, stringArray0)

# Test 3897
# --- translated method: test3897 ---
stringArray0 = Locale.getISOLanguages()
string0 = StringUtils.replaceEach("2icalmark", stringArray0, stringArray0)

# Test 3118
# --- translated method: test3118 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.replaceEach("can't find a public method for 'java.lang.Object@6cd35390.uWYk8rbU4M:vB", stringArray0, stringArray0)

# Test 1621
# --- translated method: test1621 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
string0 = StringUtils.join(objectArray0)
boolean0 = StringUtils.isNotEmpty("java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[1] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[2] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[3] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[4] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[5] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
string1 = StringUtils.replaceEach("java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1", stringArray0, stringArray0)

# Test 2350
# --- translated method: test2350 ---
string0 = StringUtils.removeEnd("+byM?=r%onDfU>w%>", "+byM?=r%onDfU>w%>")
int0 = StringUtils.indexOf("ALcegYsEkcH", '_')
stringArray0 = JArray(JClass("java.lang.String"))(0)
string1 = StringUtils.replaceEach("+byM?=r%onDfU>w%>", stringArray0, stringArray0)

# Test 2188
# --- translated method: test2188 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
string0 = StringUtils.join(objectArray0)
boolean0 = StringUtils.isNotEmpty("java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[1] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[2] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[3] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[4] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[5] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
string1 = StringUtils.replaceEach("java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1", stringArray0, stringArray0)

# Test 1019
# --- translated method: test1019 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
string0 = StringUtils.join(objectArray0)
boolean0 = StringUtils.isNotEmpty("java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[1] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[2] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[3] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[4] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[5] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
string1 = StringUtils.replaceEach("java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684", stringArray0, stringArray0)

# Test 93
# --- translated method: test93 ---
string0 = StringUtils.removeEnd("+byM?=r%onDfU>w%>", "+byM?=r%onDfU>w%>")
char0 = '_'
int0 = StringUtils.indexOf("ALcegYsEkcH", '_')
stringArray0 = JArray(JClass("java.lang.String"))(0)
string1 = StringUtils.replaceEach("+byM?=r%onDfU>w%>", stringArray0, stringArray0)

# Test 2111
# --- translated method: test2111 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(0)
string1 = StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 61
# --- translated method: test61 ---
string0 = StringUtils.uncapitalize("")
stringArray0 = JArray(JClass("java.lang.String"))(0)
string1 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 41
# --- translated method: test41 ---
string0 = "V"
int0 = StringUtils.lastIndexOf("V", 'n', (-3973))
string1 = StringUtils.overlay("08BXs", "08BXs", (-1), (-990))
string2 = StringUtils.stripAccents("V")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "08BXs08BXs"
stringArray0[1] = "A}{#IyTx0B"
stringArray0[2] = "V"
string3 = StringUtils.replaceEach("08BXs", stringArray0, stringArray0)

# Test 7537
# --- translated method: test7537 ---
string0 = StringUtils.mid("Ai(oM&<da", 76, 76)
stack0 = Stack()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = "Ai(oM&<da"
string1 = "orfu03vrf"
stringArray0[3] = "orfu03vrf"
stringArray0[4] = "Ai(oM&<da"
int0 = StringUtils.indexOfAny("Ai(oM&<da", stringArray0)
string2 = StringUtils.replaceEach("orfu03vrf", stringArray0, stringArray0)

# Test 780
# --- translated method: test780 ---
string0 = StringUtils.mid("Ai(oM&<da", 76, 0)
stack0 = Stack()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "ybe.cq.o"
stringArray0[2] = "Ai(oM&<da"
stringArray0[3] = "orfu03vrf"
stringArray0[4] = "Ai(oM&<da"
int0 = StringUtils.indexOfAny("Ai(oM&<da", stringArray0)
string1 = StringUtils.replaceEach("orfu03vrf", stringArray0, stringArray0)

# Test 3016
# --- translated method: test3016 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
locale_Category0 = Locale.Category.FORMAT
enumSet0 = EnumSet.of(locale_Category0)
string0 = StringUtils.replaceEach(".'Vhy@U", stringArray0, stringArray0)

# Test 1159
# --- translated method: test1159 ---
string0 = StringUtils.substring("?hE5rAXR*.EWLl@", 3, (-389))
int0 = StringUtils.ordinalIndexOf("?hE5rAXR*.EWLl@", "\"NR RaGy", 0)
boolean0 = StringUtils.isAlphaSpace("xP3Zg`kKG0")
string1 = StringUtils.center("xP3Zg`kKG0", 3)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "\"NR RaGy"
stringArray0[1] = "?hE5rAXR*.EWLl@"
stringArray0[2] = "xP3Zg`kKG0"
stringArray0[3] = ""
stringArray0[4] = "xP3Zg`kKG0"
stringArray0[5] = "\"NR RaGy"
string2 = StringUtils.replaceEach("xP3Zg`kKG0", stringArray0, stringArray0)

# Test 21
# --- translated method: test21_dup1 ---
string0 = StringUtils.stripStart("", "")
string1 = StringUtils.swapCase("")
boolean0 = StringUtils.isNumeric("")
stringArray0 = JArray(JClass("java.lang.String"))(0)
string2 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 590
# --- translated method: test590 ---
int0 = StringUtils.indexOfDifference("", "")
int1 = StringUtils.indexOfAnyBut("", "&*r1VX[RJZGa")
boolean0 = StringUtils.equals("", "O6")
string0 = None
boolean1 = StringUtils.isAllUpperCase(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = None
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = None
stringArray0[4] = ""
string1 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 4636
# --- translated method: test4636 ---
string0 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), 34)
int0 = StringUtils.indexOfAnyBut("file.separator", "Tg; B")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "/{}"
stringArray0[1] = "Tg; B"
stringArray0[2] = "Tg; B"
stringArray0[3] = ":ivg. "
string1 = StringUtils.replaceEach("/{}", stringArray0, stringArray0)

# Test 3433
# --- translated method: test3433 ---
string0 = ""
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "org.apache.commons.lang3.StringUtils"
stringArray0[1] = ""
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
string2 = StringUtils.replaceEach("9cLQ*", stringArray0, stringArray0)

# Test 1073
# --- translated method: test1073 ---
string0 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), ";H", 0, 0)
stringArray0 = JArray(JClass("java.lang.String"))(0)
stringArray1 = StringUtils.stripAll(stringArray0, JObject(None, JClass("java.lang.String")))
string1 = StringUtils.mid(":G^z", 13, 0)
boolean0 = StringUtils.isWhitespace(":G^z")
string2 = StringUtils.replace("6.0", "", ":G^z", 0)
string3 = StringUtils.join((Object[]) stringArray1, 'U')
string4 = " vs "
stringArray2 = StringUtils.splitPreserveAllTokens("=rXy", " vs ", 0)
string5 = StringUtils.leftPad("6.0", (-701), "")
locale0 = Locale("]", ")?Q3be", "HS")
string6 = StringUtils.replaceEachRepeatedly("|/x]WrC<:Ltl?LG", stringArray1, stringArray0)
string7 = StringUtils.replaceEach("|/x]WrC<:Ltl?LG", stringArray2, stringArray0)

# Test 2259
# --- translated method: test2259 ---
string0 = StringUtils.substringBetween("og^t^N+keF#$%ez", "hhK'6", "aq{Oz=D%Yr")
boolean0 = StringUtils.isNotEmpty("aq{Oz=D%Yr")
string1 = StringUtils.strip("Q2")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "BK?f%IS)^uS:"
stringArray0[1] = "Q2"
stringArray0[2] = None
stringArray0[3] = None
stringArray0[4] = "BK?f%IS)^uS:"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("BK?f%IS)^uS:", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2054
# --- translated method: test2054 ---
string0 = StringUtils.join((Iterable<?>) None, 'j')
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = None
stringArray0[1] = "java.text.Normalizer"
stringArray0[2] = None
stringArray0[3] = None
stringArray0[4] = None
stringArray0[5] = "java.text.Normalizer"
stringArray0[6] = "java.text.Normalizer"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("java.text.Normalizer", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2944
# --- translated method: test2944 ---
string0 = StringUtils.leftPad("", 1738, "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "defects4j.instrumentation.enabled"
stringArray0[1] = "defects4j.instrumentation.enabled"
stringArray0[2] = "y(\"P"
stringArray0[3] = "defects4j.instrumentation.enabled"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: defects4j.instrumentation.enabled
StringUtils.replaceEachRepeatedly("defects4j.instrumentation.enabled", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3035
# --- translated method: test3035 ---
string0 = "fieldexception occurred during 1.6"
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "fieldexception occurred during 1.6"
stringArray0[1] = "fieldexception occurred during 1.6"
stringArray0[2] = "InvocationTargetException occurred during 1.6 backcompat code"
stringArray0[3] = "fieldexception occurred during 1.6"
stringArray0[4] = "fieldexception occurred during 1.6"
stringArray0[5] = "fieldexception occurred during 1.6"
stringArray0[6] = "fieldexception occurred during 1.6"
stringArray0[7] = "fieldexception occurred during 1.6"
stringArray0[8] = "0et-R"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: fieldexception occurred during 1.6
StringUtils.replaceEachRepeatedly("fieldexception occurred during 1.6", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3314
# --- translated method: test3314 ---
string0 = StringUtils.leftPad("", 1738, "y(\"P")
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = string2
stringArray0[1] = string0
stringArray0[2] = ""
stringArray0[3] = string2
stringArray0[4] = ""
stringArray0[5] = string2
stringArray0[6] = "normalize"
stringArray0[7] = "&.A.xs8T-NSF"
stringArray0[8] = string0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: &.A.xs8T-NSF
StringUtils.replaceEachRepeatedly("&.A.xs8T-NSF", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3698
# --- translated method: test3698 ---
stringArray0 = StringUtils.splitPreserveAllTokens("<M9N[")
boolean0 = StringUtils.endsWithIgnoreCase("pbn5", "ClassNotFoundException occurred during 1.6 backcompat code")
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray1[1] = "<M9N["
stringArray1[2] = "K"
stringArray1[3] = "Cannot pad a negative amount: "
stringArray1[4] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray1[5] = "K"
stringArray1[7] = "<M9N["
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 1
StringUtils.replaceEachRepeatedly("K", stringArray1, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3376
# --- translated method: test3376 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray1 = JArray(JClass("java.lang.String"))(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 5
StringUtils.replaceEachRepeatedly("i", stringArray1, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3667
# --- translated method: test3667 ---
string0 = StringUtils.join((Iterable<?>) None, 'j')
string1 = StringUtils.repeat(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-2351))
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string2 = StringUtils.substring("InvocationTargetException occurred during 1.6 backcompat code", (-2786), (-2351))
string3 = StringUtils.repeat(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1))
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = None
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[4] = None
stringArray0[5] = None
stringArray0[6] = None
stringArray0[7] = "org.apache.commons.lang3.CharUtils"
stringArray0[8] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("IllegalAccessException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1600
# --- translated method: test1600 ---
string0 = StringUtils.join((Iterable<?>) None, '^')
string1 = StringUtils.repeat(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-2351))
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string2 = StringUtils.substring("int", (-2786), (-2351))
string3 = StringUtils.repeat(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1))
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = None
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[4] = None
stringArray0[5] = None
stringArray0[6] = None
stringArray0[7] = "org.apache.commons.lang3.C8arUtils"
stringArray0[8] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("IllegalAccessException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2185
# --- translated method: test2185 ---
string0 = StringUtils.substringBetween("og^t^N+keF#$%ez", "hhK'6", "aq{Oz=D%Yr")
boolean0 = StringUtils.isNotEmpty("aq{Oz=D%Yr")
string1 = StringUtils.strip("Q2")
string2 = StringUtils.substring("og^t^N+keF#$%ez", (-1485), 1837)
string3 = StringUtils.remove(JObject(None, JClass("java.lang.String")), "o/Res")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[0] = None
stringArray0[2] = "o/Res"
stringArray0[3] = "og^t^N+keF#$%ez"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("og^t^N+keF#$%ez", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3148
# --- translated method: test3148 ---
string0 = StringUtils.leftPad("", 1738, "y(\"P")
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
string4 = StringUtils.replaceEach("[Defects4J_BugReport_Violation]", stringArray0, stringArray0)

# Test 3744
# --- translated method: test3744 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
boolean0 = StringUtils.isWhitespace("htByR6j}vt")
stringArray1 = StringUtils.splitPreserveAllTokens("htByR6j}vt", "ClassNotFoundException occurred during 1.6 backcompat code")
string0 = StringUtils.replaceEach("", stringArray0, stringArray1)

# Test 2185
# --- translated method: test2185 ---
string0 = StringUtils.substringBetween("og^t^N+keF#$%ez", "hhK'6", "aq{Oz=D%Yr")
boolean0 = StringUtils.isNotEmpty("aq{Oz=D%Yr")
string1 = StringUtils.strip("Q2")
string2 = StringUtils.substring("og^t^N+keF#$%ez", (-1485), 1837)
string3 = StringUtils.remove(JObject(None, JClass("java.lang.String")), "o/Res")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[0] = None
stringArray0[2] = "o/Res"
stringArray0[3] = "og^t^N+keF#$%ez"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("og^t^N+keF#$%ez", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3148
# --- translated method: test3148 ---
string0 = StringUtils.leftPad("", 1738, "y(\"P")
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
string4 = StringUtils.replaceEach("[Defects4J_BugReport_Violation]", stringArray0, stringArray0)

# Test 3744
# --- translated method: test3744 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
boolean0 = StringUtils.isWhitespace("htByR6j}vt")
stringArray1 = StringUtils.splitPreserveAllTokens("htByR6j}vt", "ClassNotFoundException occurred during 1.6 backcompat code")
string0 = StringUtils.replaceEach("", stringArray0, stringArray1)

# Test 3148
# --- translated method: test3148 ---
string0 = StringUtils.leftPad("", 1738, "y(\"P")
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
string4 = StringUtils.replaceEach("[Defects4J_BugReport_Violation]", stringArray0, stringArray0)

# Test 3517
# --- translated method: test3517 ---
stringArray0 = StringUtils.splitPreserveAllTokens("<M9N[")
boolean0 = StringUtils.endsWithIgnoreCase("pbn5", "\"Cre")
stringArray1 = StringUtils.split("", "", 7)
string0 = StringUtils.defaultString("<M9N[", "\"Cre")
string1 = StringUtils.repeat("", "\"Cre", 0)
string2 = StringUtils.removeStart("", "<M9N[")
string3 = StringUtils.replaceEachRepeatedly("LINUX", stringArray0, stringArray0)
string4 = StringUtils.join((Object[]) stringArray1, "<M9N[", 10, 0)
string5 = StringUtils.repeat("", 8192)
string6 = StringUtils.strip("o/Res")
string7 = StringUtils.substring("5m;dV_~C~qX;", 486, 10)
string8 = StringUtils.remove("", "")
string9 = StringUtils.defaultIfEmpty("", "c(/Rh9dZM\"")
boolean1 = StringUtils.contains("", "X:UB$RC")
boolean2 = StringUtils.isWhitespace("<M9N[")
stringArray2 = StringUtils.splitPreserveAllTokens("LINUX", "")
string10 = StringUtils.replaceEach("LINUX", stringArray0, stringArray1)

# Test 2590
# --- translated method: test2590 ---
string0 = StringUtils.left("/JQkzqI@dS-5Qj$#,9[", (-247))
boolean0 = StringUtils.startsWith("/JQkzqI@dS-5Qj$#,9[", "k")
string1 = "IllegalAccessException occurred during 1.6 backcompat code"
string2 = StringUtils.removeEndIgnoreCase("/JQkzqI@dS-5Qj$#,9[", "IllegalAccessException occurred during 1.6 backcompat code")
boolean1 = StringUtils.isNotBlank("IllegalAccessException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "k"
string3 = StringUtils.replaceEach("ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 2614
# --- translated method: test2614 ---
string0 = StringUtils.remove("java.text.Normalizer", 'w')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "@+nNx_e5"
stringArray0[1] = "@+nNx_e5"
stringArray0[2] = "java.text.Normalizer"
stringArray0[3] = "java.text.Normalizer"
stringArray0[4] = "@+nNx_e5"
stringArray0[5] = "@+nNx_e5"
string1 = StringUtils.replaceEach("@+nNx_e5", stringArray0, stringArray0)

# Test 1942
# --- translated method: test1942 ---
string0 = StringUtils.swapCase("/JQkzqI@dS-5Qj$#,9[")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "/JQkzqI@dS-5Qj$#,9["
stringArray0[1] = "/jqKZQi@Ds-5qJ$#,9["
stringArray0[2] = "/JQkzqI@dS-5Qj$#,9["
stringArray0[3] = ""
stringArray0[4] = "k"
string1 = StringUtils.replaceEach("/JQkzqI@dS-5Qj$#,9[", stringArray0, stringArray0)

# Test 2962
# --- translated method: test2962 ---
string0 = "', is neither of type Map.Entry nor n Array"
int0 = StringUtils.indexOfAnyBut("', is neither of type Map.Entry nor n Array", "', is neither of type Map.Entry nor n Array")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "', is neither of type Map.Entry nor n Array"
stringArray0[1] = "', is neither of type Map.Entry nor n Array"
stringArray0[2] = "1.5"
int1 = StringUtils.lastIndexOfAny("1.5", stringArray0)
string1 = StringUtils.replaceEach("L*N", stringArray0, stringArray0)

# Test 3273
# --- translated method: test3273 ---
string0 = StringUtils.leftPad("o[A>#]SzD`r1BT", 7, ".preferencesfacto")
string1 = StringUtils.mid("o[A>#]SzD`r1BT", 7, 16)
int0 = StringUtils.indexOf(" vs ", "Cs]O^:")
charArray0 = new char[7]
charArray0[0] = 'v'
charArray0[1] = '<'
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "H`@F$"
stringArray0[1] = "H`@F$"
stringArray0[2] = "o[A>#]SzD`r1BT"
stringArray0[3] = "Cs]O^:"
stringArray0[4] = " vs "
string2 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 3893
# --- translated method: test3893 ---
string0 = StringUtils.center("HL,", 237)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "HL,"
stringArray0[1] = "HL,"
stringArray0[2] = "]?`L|[X)"
stringArray0[3] = "HL,"
stringArray0[4] = "4>|)I12k8hx(O+:b"
stringArray0[5] = "RBw'`Ep"
string1 = StringUtils.replaceEach("4>|)I12k8hx(O+:b", stringArray0, stringArray0)

# Test 1158
# --- translated method: test1158 ---
int0 = StringUtils.indexOfAnyBut("?Z8X9aVf2/3nY", "?Z8X9aVf2/3nY")
boolean0 = StringUtils.isBlank("', is neither of type Map.Entry nor n Array")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "', is neither of type Map.Entry nor n Array"
stringArray0[1] = "?Z8X9aVf2/3nY"
stringArray0[2] = "1.5"
int1 = StringUtils.lastIndexOfAny("1.5", stringArray0)
string0 = StringUtils.replaceEach("1.5", stringArray0, stringArray0)

# Test 864
# --- translated method: test864 ---
string0 = "yZB$Nsld[:Dj1:t<"
int0 = StringUtils.indexOfAnyBut("yZB$Nsld[:Dj1:t<", "?Z8X9aVf2/3nY")
boolean0 = StringUtils.isBlank("?Z8X9aVf2/3nY")
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "?Z8X9aVf2/3nY"
stringArray0[1] = "?Z8X9aVf2/3nY"
int1 = StringUtils.lastIndexOfAny("java.vm.version", stringArray0)
string1 = StringUtils.replaceEach("L*N", stringArray0, stringArray0)

# Test 2593
# --- translated method: test2593 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
int1 = StringUtils.indexOf(">Z~s/W", '?', 595)
string1 = StringUtils.replaceEach(">Z~s/W", stringArray0, stringArray0)

# Test 3244
# --- translated method: test3244 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")))
char0 = 'p'
int0 = StringUtils.indexOf("Minimum abbreviation width with offset is 7", 'p', 593)
string0 = StringUtils.replaceEach("Minimum abbreviation width with offset is 7", stringArray0, stringArray0)

# Test 2831
# --- translated method: test2831 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = "S"
string1 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
int1 = StringUtils.indexOf(">Z~s/W", '?', 595)
string2 = StringUtils.replaceEach(">Z~s/W", stringArray0, stringArray0)

# Test 2257
# --- translated method: test2257 ---
stringArray0 = JArray(JClass("java.lang.String"))(6)
string0 = StringUtils.swapCase("g$wth")
stringArray1 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
int0 = StringUtils.indexOf("^)d-", '<', 595)
string1 = StringUtils.replaceEach("G$WTH", stringArray0, stringArray1)

# Test 1895
# --- translated method: test1895 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
int1 = StringUtils.indexOf(">Z~s/W", '?', 595)
string1 = StringUtils.replaceEach(">Z~s/W", stringArray0, stringArray0)

# Test 1245
# --- translated method: test1245 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
int1 = StringUtils.indexOf(">Z~s/W", '?', 595)
string1 = StringUtils.replaceEach(">Z~s/W", stringArray0, stringArray0)

# Test 2334
# --- translated method: test2334 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "3G?X5!"
string0 = StringUtils.replaceEach("3G?X5!", stringArray0, stringArray0)

# Test 2243
# --- translated method: test2243 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "V`<o+D#GV$"
stringArray1 = StringUtils.stripAll(stringArray0, "V`<o+D#GV$")
boolean0 = StringUtils.isAlpha("V`<o+D#GV$")
string0 = StringUtils.substringBeforeLast("V`<o+D#GV$", "V`<o+D#GV$")
linkedHashSet0 = LinkedHashSet()
linkedHashSet0.clear()
string1 = "Gd$)kq[,6\\b"
boolean1 = StringUtils.isAlphaSpace("V`<o+D#GV$")
string2 = StringUtils.chomp("V`<o+D#GV$", "")
string3 = StringUtils.replaceEach("=", stringArray1, stringArray0)

# Test 2702
# --- translated method: test2702 ---
int0 = (-254)
string0 = StringUtils.rightPad("short", (-254), "/05Y-W~x>Zqo_A5%)X")
string1 = " vlhhx5[dk,;c{h?"
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = " x]iE2Yi"
stringArray0[1] = " x]iE2Yi"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0:  x]iE2Yi
StringUtils.replaceEachRepeatedly(" x]iE2Yi", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2042
# --- translated method: test2042 ---
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
char0 = '\"'
string0 = StringUtils.join((Iterable<?>) serviceLoader0, '\"')
string1 = StringUtils.chomp("5q!", "")
string2 = "="
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "="
string3 = StringUtils.replaceEach("5._(=6`2U", stringArray0, stringArray0)

# Test 2042
# --- translated method: test2042 ---
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
char0 = '\"'
string0 = StringUtils.join((Iterable<?>) serviceLoader0, '\"')
string1 = StringUtils.chomp("5q!", "")
string2 = "="
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "="
string3 = StringUtils.replaceEach("5._(=6`2U", stringArray0, stringArray0)

# Test 800
# --- translated method: test800 ---
locale0 = Locale.forLanguageTag("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
string0 = StringUtils.join((Iterable<?>) serviceLoader0, '(')
string1 = StringUtils.chomp("LfjsaEJ+D", "5q!")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "5q!"
stringArray0[1] = "5.1"
stringArray0[2] = ""
stringArray0[3] = "="
stringArray0[4] = "LfjsaEJ+D"
stringArray0[5] = "5._(=6`2U"
stringArray0[6] = "LfjsaEJ+D"
stringArray0[7] = "="
stringArray0[8] = "LfjsaEJ+D"
string2 = StringUtils.replaceEach("=", stringArray0, stringArray0)

# Test 921
# --- translated method: test921 ---
stringUtils0 = StringUtils()
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = "R$3`"
stringArray0[2] = "NFD"
stringArray0[3] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[4] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[5] = ")4Ob%Tyn/hR&0%@!|]r"
stringArray0[6] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[7] = "org.apache.commons.lang3.ArrayUtils"
string0 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 2143
# --- translated method: test2143 ---
stringUtils0 = StringUtils()
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = "R$3`"
stringArray0[2] = "NFD"
stringArray0[3] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[4] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[5] = ")4Ob%Tyn/hR&0%@!|]r"
stringArray0[6] = "R$3`"
stringArray0[7] = "org.apache.commons.lang3.ArrayUtils"
string0 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 1971
# --- translated method: test1971 ---
stringArray0 = StringUtils.splitByWholeSeparator("FMEloi#+", "FMEloi#+")
string0 = StringUtils.leftPad("FMEloi#+", 0)
string1 = StringUtils.chop("java.vendor")
string2 = StringUtils.join((Object[]) stringArray0, '{', 0, 0)
string3 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 602
# --- translated method: test602 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
string0 = StringUtils.replaceEach(JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)

# Test 1599
# --- translated method: test1599 ---
string0 = StringUtils.leftPad("*Me0Yz/E", 0, '?')
stringArray0 = StringUtils.split("*Me0Yz/E", '/')
boolean0 = StringUtils.isAlphanumeric("*Me0Yz/E")
string1 = StringUtils.abbreviate("~>y#Rp[g", 1187)
string2 = StringUtils.getCommonPrefix(stringArray0)
string3 = "-U?rAJ?SAHnG*: $"
int0 = StringUtils.countMatches("Myv", "*Me0Yz/E")
string4 = StringUtils.stripEnd("OU%r8CT_", "OU%r8CT_")
string5 = StringUtils.lowerCase("-U?rAJ?SAHnG*: $")
string6 = StringUtils.rightPad("/5@Rv;", 33, "65u")
string7 = "k&FNF%-/3@$~$"
int1 = StringUtils.indexOfAny("k&FNF%-/3@$~$", (char[]) None)
string8 = StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 1183
# --- translated method: test1183 ---
string0 = StringUtils.leftPad("*Me0Yz/E", 0, '?')
stringArray0 = StringUtils.split("*Me0Yz/E", '/')
boolean0 = StringUtils.isAlphanumeric("*Me0Yz/E")
string1 = StringUtils.abbreviate("~>y#Rp[g", 1187)
string2 = StringUtils.getCommonPrefix(stringArray0)
string3 = "-U?rAJ?SAHnG*: $"
int0 = StringUtils.countMatches("Myv", "*Me0Yz/E")
string4 = StringUtils.stripEnd("OU%r8CT_", "OU%r8CT_")
string5 = StringUtils.lowerCase("-U?rAJ?SAHnG*: $")
string6 = StringUtils.rightPad("/5@Rv;", 33, "65u")
int1 = StringUtils.indexOfAny("k&FNF%-/3@$~$", (char[]) None)
string7 = StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 3445
# --- translated method: test3445 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string0 = StringUtils.join(objectArray0, '5')
string1 = "\\u"
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = "AIX"
stringArray0[2] = ""
stringArray0[3] = string1
stringArray0[4] = ""
stringArray0[5] = ""
string2 = StringUtils.replaceEach(string1, stringArray0, stringArray0)

# Test 2936
# --- translated method: test2936 ---
string0 = StringUtils.left("fileB.separatoH", 128)
string1 = "Index: "
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string2 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
string3 = "..."
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
string4 = StringUtils.replaceEach("NFD", stringArray0, stringArray0)

# Test 3139
# --- translated method: test3139 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
string2 = StringUtils.replaceEach("NFD", stringArray0, stringArray0)

# Test 2739
# --- translated method: test2739 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("fileB.separatoH", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "fileB.separatoH"
stringArray0[2] = "fileB.separatoH"
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
string2 = StringUtils.replaceEach("NFD", stringArray0, stringArray0)

# Test 3404
# --- translated method: test3404 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string1 = StringUtils.right("NFD", 128)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
string2 = StringUtils.replaceEach("NFD", stringArray0, stringArray0)

# Test 3574
# --- translated method: test3574 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("fileB.separatoH", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "fileB.separatoH"
stringArray0[2] = "fileB.separatoH"
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
string2 = StringUtils.replaceEach("NFD", stringArray0, stringArray0)

# Test 2931
# --- translated method: test2931 ---
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "NFD"
stringArray0[1] = "e#yt;d4x+_m F-@?.g(M1#5Dz_rs1\"zO"
stringArray0[2] = "Index: "
string0 = StringUtils.replaceEach("e#yt;d4x+_m F-@?.g(M1#5Dz_rs1\"zO", stringArray0, stringArray0)

# Test 2291
# --- translated method: test2291 ---
string0 = StringUtils.left("fileB.separatoH", 128)
boolean0 = StringUtils.contains("sjV~Cf", '`')
int0 = 391
string1 = StringUtils.rightPad("NKD", 391, '`')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NKD"
stringArray0[1] = "sjV~Cf"
stringArray0[2] = "..."
stringArray0[3] = "NKD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````"
string2 = StringUtils.replaceEach("NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````", stringArray0, stringArray0)

# Test 3783
# --- translated method: test3783 ---
string0 = StringUtils.left("fileB.separatoH", 128)
int0 = 391
string1 = StringUtils.rightPad("NKD", 391, '`')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NKD"
stringArray0[1] = "sjV~Cf"
stringArray0[2] = "..."
stringArray0[3] = "NKD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````"
string2 = StringUtils.replaceEach("NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````", stringArray0, stringArray0)

# Test 2330
# --- translated method: test2330_dup1 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
string0 = StringUtils.replaceEach("java.awt.fonts", stringArray0, stringArray0)

# Test 3037
# --- translated method: test3037 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
string0 = StringUtils.replaceEach("ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 3558
# --- translated method: test3558 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
string0 = StringUtils.replaceEach("ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 2273
# --- translated method: test2273 ---
string0 = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0 = StringUtils.splitPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code")
string1 = StringUtils.replaceEach("ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 1506
# --- translated method: test1506 ---
int0 = 2851
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
string0 = StringUtils.replaceEach("ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 23
# --- translated method: test23 ---
string0 = StringUtils.replaceChars("", '#', 'I')
string1 = StringUtils.substringBetween("", "defects4j.instrumentation.enabled")
string2 = StringUtils.removeEnd("", "|nw@iP)Nwb5^@FAkr$")
int0 = StringUtils.indexOf("^Sq(9?W}t]k", 'T')
stringArray0 = StringUtils.splitPreserveAllTokens("Index: ")
stringArray1 = StringUtils.splitByWholeSeparator("", JObject(None, JClass("java.lang.String")), (-1))
stringUtils0 = StringUtils()
int1 = (-3493)
string3 = StringUtils.center("", (-3493), "1Si/Y")
string4 = StringUtils.rightPad("", (-1), '0')
string5 = StringUtils.repeat("", (-1))
stringArray2 = StringUtils.splitByWholeSeparatorPreserveAllTokens("AUX", "")
string6 = StringUtils.replaceEach("", stringArray1, stringArray1)

# Test 2974
# --- translated method: test2974 ---
string0 = "(V`~iBV060-GQ"
string1 = "r`la.awt.fonts"
string2 = ""
string3 = StringUtils.substringAfter("(V`~iBV060-GQ", "`I=3%znm9pd")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "`I=3%znm9pd"
stringArray0[1] = "`I=3%znm9pd"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "r`la.awt.fonts"
stringArray0[6] = "(V`~iBV060-GQ"
string4 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 2248
# --- translated method: test2248 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "(V`iB060-G"
string0 = StringUtils.replaceEach("(V`iB060-G", stringArray0, stringArray0)

# Test 2630
# --- translated method: test2630 ---
string0 = StringUtils.substringAfter("(V`~iBV060-GQ", "`I=3%znm9pd")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[1] = "`I=3%znm9pd"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "r`la.awt.fonts"
stringArray0[6] = "(V`~iBV060-GQ"
string1 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 1350
# --- translated method: test1350 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "(V`~iBV060-GQ"
string0 = StringUtils.replaceEach("(V`~iBV060-GQ", stringArray0, stringArray0)

# Test 2952
# --- translated method: test2952 ---
stringArray0 = StringUtils.split("8")
string0 = StringUtils.lowerCase("J")
stringArray1 = StringUtils.splitByWholeSeparator("J", "8")
string1 = "g|[0T\""
string2 = StringUtils.replaceEach("g|[0T\"", stringArray0, stringArray1)

# Test 2136
# --- translated method: test2136 ---
string0 = "\\u000"
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = string0
stringArray0[1] = string0
string1 = StringUtils.replaceEach("4An;(,o-W`", stringArray0, stringArray0)

# Test 2547
# --- translated method: test2547 ---
int0 = StringUtils.indexOfDifference("ClassNotFoundException occurred during 1.6 backcompat code", "D[ OaJ!1I!A^$ec_")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "9@F]-j"
stringArray0[1] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0[2] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0[3] = "c2M6\r.-+/"
stringArray0[4] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0[5] = "8QVp)QDlXXs=jy\"!{YO"
stringArray0[6] = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0[7] = "D[ OaJ!1I!A^$ec_"
stringArray0[8] = "c2M6\r.-+/"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: 8QVp)QDlXXs=jy\"!{YO
StringUtils.replaceEachRepeatedly("8QVp)QDlXXs=jy\"!{YO", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3819
# --- translated method: test3819 ---
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "(5d,F#"
stringArray0[1] = "2gt"
stringArray0[2] = "(5d,F#"
stringArray0[3] = "(5d,F#"
stringArray0[4] = "ava.runtime.version"
stringArray0[5] = ">}TbI`nuw"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: ava.runtime.version
StringUtils.replaceEachRepeatedly("ava.runtime.version", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3767
# --- translated method: test3767 ---
boolean0 = StringUtils.equals("#x", "#x")
string0 = "Ww00b)Fi4q4i!Pk.>dE"
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
string2 = StringUtils.replaceEach("#x", stringArray1, stringArray0)

# Test 3767
# --- translated method: test3767 ---
boolean0 = StringUtils.equals("#x", "#x")
string0 = "Ww00b)Fi4q4i!Pk.>dE"
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
string2 = StringUtils.replaceEach("#x", stringArray1, stringArray0)

# Test 3281
# --- translated method: test3281 ---
boolean0 = StringUtils.equals("#f*x", "#f*x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#f*x")
stringArray0 = StringUtils.splitByCharacterType("#f*x")
boolean1 = StringUtils.isAlpha("#f*x")
stringArray1 = StringUtils.stripAll(stringArray0)
string0 = StringUtils.swapCase("boolean")
string1 = StringUtils.right("boolean", 0)
string2 = "pRMP5nInL9W<"
string3 = StringUtils.replaceEach("pRMP5nInL9W<", stringArray1, stringArray0)

# Test 3590
# --- translated method: test3590 ---
string0 = "#x"
boolean0 = StringUtils.equals("#x", "#x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
string2 = StringUtils.replaceEach("#x", stringArray1, stringArray0)

# Test 1488
# --- translated method: test1488 ---
boolean0 = StringUtils.equals("#f*x", "#f*x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#f*x")
stringArray0 = StringUtils.splitByCharacterType("#f*x")
boolean1 = StringUtils.isAlpha("#f*x")
stringArray1 = StringUtils.stripAll(stringArray0)
string0 = StringUtils.swapCase("boolean")
string1 = StringUtils.right("boolean", 0)
string2 = StringUtils.replaceEach("pRMP5nInL9W<", stringArray1, stringArray0)

# Test 3620
# --- translated method: test3620 ---
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string0 = StringUtils.join((Iterable<?>) priorityQueue0, "C")
string1 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
string2 = "DO#As]JSB*95?k#>qB"
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
string3 = StringUtils.replaceEach("+6#70dDw}$", stringArray0, stringArray0)

# Test 2626
# --- translated method: test2626 ---
string0 = "C"
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string1 = "#"
string2 = StringUtils.join((Iterable<?>) priorityQueue0, "C")
string3 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
string4 = priorityQueue0.remove()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
string5 = StringUtils.replaceEach("+6#70dDw}$", stringArray0, stringArray0)

# Test 3834
# --- translated method: test3834 ---
string0 = ""
string1 = StringUtils.replace("", "", "")
boolean0 = StringUtils.isEmpty("")
treeSet0 = TreeSet()
boolean1 = treeSet0.add("normalize")
priorityQueue0 = PriorityQueue((SortedSet<? extends String>) treeSet0)
boolean2 = priorityQueue0.add("")
string2 = StringUtils.join((Iterable<?>) priorityQueue0, "")
string3 = StringUtils.defaultString("R=1:(-SR")
iterator0 = treeSet0.iterator()
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "DO#As]JSB*95?k#>qB"
stringArray0[2] = ""
stringArray0[3] = "R=1:(-SR"
stringArray0[4] = "normalize"
stringArray0[5] = ""
stringArray0[6] = "java.vm.version"
stringArray0[7] = "R=1:(-SR"
stringArray0[8] = "normalize"
string4 = StringUtils.replaceEach("DO#As]JSB*95?k#>qB", stringArray0, stringArray0)

# Test 2490
# --- translated method: test2490 ---
string0 = "C"
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string1 = StringUtils.join((Iterable<?>) priorityQueue0, "C")
string2 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
string3 = StringUtils.replaceEach("+6#70dDw}$", stringArray0, stringArray0)

# Test 15
# --- translated method: test15 ---
stringArray0 = JArray(JClass("java.lang.String"))(0)
string0 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 609
# --- translated method: test609 ---
string0 = StringUtils.leftPad("NoSuchMethodException occurred during 1.6 backcompat cHde", 1808)
string1 = StringUtils.defaultString("NoSuchMethodException occurred during 1.6 backcompat cHde")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NoSuchMethodException occurred during 1.6 backcompat cHde"
stringArray0[1] = string0
stringArray0[2] = "NoSuchMethodException occurred during 1.6 backcompat cHde"
string2 = StringUtils.replaceEach("GX/+ bmDnj)f`Ty", stringArray0, stringArray0)

# Test 1834
# --- translated method: test1834 ---
string0 = StringUtils.upperCase("[I-pr)^~ b")
string1 = StringUtils.upperCase("[I-PR)^~ B")
string2 = StringUtils.replace("[I-pr)^~ b", "[I-pr)^~ b", "|]&VLS$9s6k5]5k[", (-2792))
string3 = StringUtils.substringBefore("4.1", "[I-PR)^~ B")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "[I-pr)^~ b"
stringArray0[1] = "uKIY0"
stringArray0[2] = "uKIY0"
stringArray0[3] = "tL<AVLNj^"
stringArray0[4] = "&a~KB%d{$HV|eS:"
stringArray0[5] = "tL<AVLNj^"
stringArray0[6] = "uKIY0"
string4 = StringUtils.replaceEach("uKIY0", stringArray0, stringArray0)

# Test 703
# --- translated method: test703 ---
boolean0 = StringUtils.containsOnly("", "")
string0 = StringUtils.deleteWhitespace("!]qozU3")
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "!]qozU3"
stringArray0[1] = "<MChjXwO88:"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = ""
stringArray1[1] = "xt"
stringArray1[2] = "/>s"
stringArray1[3] = "/>s"
stringArray1[4] = "^KAtiqi^\"|b2>"
stringArray1[5] = "normalize"
stringArray1[6] = "/>s"
stringArray1[7] = ""
stringArray1[8] = "!]qozU3"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 2 vs 9
StringUtils.replaceEachRepeatedly("<MChjXwO88:", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 500
# --- translated method: test500 ---
boolean0 = StringUtils.containsOnly("", "")
string0 = StringUtils.deleteWhitespace("!]qozU3")
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject("!]qozU3", JClass("java.lang.Object"))
objectArray0[1] = JObject("!]qozU3", JClass("java.lang.Object"))
string1 = "va"
int0 = StringUtils.indexOfAnyBut(">", "va")
string2 = StringUtils.removeEnd("!]qozU3", "")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = "!]qozU3"
stringArray0[2] = "!]qozU3"
stringArray0[3] = "!]qozU3"
stringArray0[4] = "b#1lp>.<&3J}"
stringArray0[5] = ">"
stringArray0[6] = "!]qozU3"
stringArray0[7] = ">"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: !]qozU3
StringUtils.replaceEachRepeatedly("!]qozU3", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1768
# --- translated method: test1768 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
string0 = StringUtils.replaceEach("The character must not be None", stringArray0, stringArray0)

# Test 1665
# --- translated method: test1665 ---
stringArray0 = StringUtils.split("")
string0 = StringUtils.strip("", "")
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
string2 = StringUtils.replaceEach("", stringArray0, stringArray0)
stringArray1 = StringUtils.split("J^mG.wVkA'8Sj0_k", "", 1413)
string3 = StringUtils.removeStart("/;80b q.", "byte")
string4 = StringUtils.remove("", "/;80b q.")
string5 = StringUtils.abbreviate("JKG:", (-3977), 49)
string6 = StringUtils.replaceEach("JKG:", stringArray0, stringArray1)

# Test 1269
# --- translated method: test1269 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
string0 = StringUtils.replaceEach("The character must not be None", stringArray0, stringArray0)

# Test 1928
# --- translated method: test1928 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "yHR|vvpT*v&g("
stringArray0[1] = "yHR|vvpT*v&g("
stringArray0[2] = "yHR|vvpT*v&g("
string0 = StringUtils.replaceEach("yHR|vvpT*v&g(", stringArray0, stringArray0)

# Test 97
# --- translated method: test97 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
string0 = StringUtils.replaceEach("The character must not be None", stringArray0, stringArray0)

# Test 1621
# --- translated method: test1621_dup1 ---
stringArray0 = StringUtils.split("ClassNotFoundException occurred during 1.6 backcompat code")
string0 = StringUtils.strip("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code")
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
string2 = StringUtils.replaceEach("", stringArray0, stringArray0)

# Test 1625
# --- translated method: test1625 ---
boolean0 = StringUtils.equals("", "0")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "timetolive of "
stringArray0[2] = "timetolive of "
stringArray0[3] = "PRnX3nYyAQ6JCeZfQ"
stringArray0[4] = ""
stringArray0[5] = "timetolive of "
stringArray0[6] = "timetolive of "
stringArray0[7] = "timetolive of "
stringArray0[8] = "timetolive of "
string0 = StringUtils.replaceEach("timetolive of ", stringArray0, stringArray0)

# Test 923
# --- translated method: test923 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
string0 = "9D@w98+"
string1 = StringUtils.replaceEach("9D@w98+", stringArray0, stringArray0)
