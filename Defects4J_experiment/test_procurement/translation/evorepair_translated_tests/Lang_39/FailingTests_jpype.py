# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_39\FailingTests.java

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

# Test 1908
# --- translated method: test1908 ---
stringArray0 = StringUtils.splitByCharacterType("Cyr5;E")
stringArray1 = StringUtils.splitByCharacterType("org.apache.commons.lang3.StringUtils")
int0 = StringUtils.lastIndexOf("yNL*/", 'U')
string0 = StringUtils.replaceChars("", 'U', '&')
string1 = StringUtils.reverse("[<(")
string2 = StringUtils.substringAfterLast("(<[", "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 13
StringUtils.replaceEach("bGOT", stringArray0, stringArray1)

# Test 1392
# --- translated method: test1392 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 1359
# --- translated method: test1359 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 1534
# --- translated method: test1534 ---
string0 = StringUtils.removeStart("", "")
string1 = StringUtils.center("?V2", 1766)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = string1
stringArray0[2] = ""
stringArray0[4] = "?V2"
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("TimeToLive of ", stringArray0, stringArray0)

# Test 1316
# --- translated method: test1316 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0)

# Test 2908
# --- translated method: test2908 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "?vk]Y11NEZJC"
stringArray0[1] = "("
stringArray0[2] = "?vk]Y11NEZJC"
stringArray0[3] = ""
stringArray0[4] = None
stringArray0[5] = "org.apache.commons.lang3.stringutils"
stringArray0[6] = ""
stringArray0[7] = "?vk]Y11NEZJC"
stringArray0[8] = "("
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("(", stringArray0, stringArray0)

# Test 2147
# --- translated method: test2147 ---
string0 = StringUtils.remove("", 'v')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = "Search and Replace array lengths don't match: O3*R "
string1 = StringUtils.overlay("[L[L", "[L[L", (-2647), (-1675))
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "Search and Replace array lengths don't match: O3*R "
stringArray1[1] = "Search and Replace array lengths don't match: O3*R "
stringArray1[2] = "[L[L"
stringArray1[3] = None
stringArray1[4] = "Search and Replace array lengths don't match: O3*R "
stringArray1[5] = ""
stringArray1[6] = "Search and Replace array lengths don't match: O3*R "
stringArray1[7] = None
string2 = StringUtils.center("[L[L[L[L", JInt('v'), "Search and Replace array lengths don't match: O3*R ")
string3 = StringUtils.substringAfterLast("Search and Replace array lengths don't match: O3*R ", "eY[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 8
StringUtils.replaceEach("Strings must no* be None", stringArray0, stringArray1)

# Test 2732
# --- translated method: test2732 ---
string0 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "}XNT&/4S5{.sj"
stringArray0[1] = "}XNT&/4S5{.sj"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("}XNT&/4S5{.sj", stringArray0, stringArray0)

# Test 2330
# --- translated method: test2330 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("AYnA6+MFJ", "L", 65)
string0 = StringUtils.trimToNull("H 1H$&vGgme*&,,yLw")
stringArray1 = JArray(JClass("java.lang.String"))(5)
stringArray1[0] = "AYnA6+MFJ"
stringArray1[2] = "H 1H$&vGgme*&,,yLw"
stringArray1[3] = "il"
stringArray1[4] = " "
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("il", stringArray1, stringArray1)

# Test 2551
# --- translated method: test2551 ---
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[1] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[2] = "os/2"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("IllegalAccessException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 1859
# --- translated method: test1859 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = ""
stringArray1[1] = "g,p"
stringArray1[2] = "i(uY\"<zn7c|0;c"
stringArray1[3] = "?y=n@q#t7idd6^&e"
string2 = "!/\\bTzkcjZrO-MA2Gp"
stringArray1[4] = "!/\bTzkcjZrO-MA2Gp"
stringArray1[5] = ""
stringArray1[6] = ""
stringArray1[7] = ""
stringArray1[8] = "(_B0"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 5
StringUtils.replaceEach("(_B0", stringArray1, stringArray0)

# Test 9
# --- translated method: test9 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 3
# --- translated method: test3 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 560
# --- translated method: test560 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf("", JObject(None, JClass("java.lang.String")))
int1 = StringUtils.countMatches(JObject(None, JClass("java.lang.String")), "")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = None
stringArray0[1] = "5JV@,IQMQs"
stringArray0[2] = "   "
stringArray0[3] = "5JV@,IQMQs"
stringArray0[4] = ""
stringArray0[5] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("   ", stringArray0, stringArray0)

# Test 1131
# --- translated method: test1131 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 774
# --- translated method: test774 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0)

# Test 1613
# --- translated method: test1613 ---
string0 = StringUtils.removeStart("", "")
string1 = StringUtils.center("?V2", 1766)
stringArray0 = JArray(JClass("java.lang.String"))(24)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = string1
stringArray0[2] = ""
stringArray0[4] = "?V2"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("?V2", stringArray0, stringArray0)

# Test 1386
# --- translated method: test1386 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.substringBetween("i(uY\"<zn7c|0;c", "i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled")
int0 = StringUtils.indexOf("i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled")
int1 = StringUtils.countMatches("G)YI\"uB*Q6Gd%", JObject(None, JClass("java.lang.String")))
string2 = StringUtils.overlay("i(uY\"<zn7c|0;c", "G)YI\"uB*Q6Gd%", (-1), (-1))
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "G)YI\"uB*Q6Gd%i(uY\"<zn7c|0;c"
stringArray0[1] = "g&'!o.\"Q6c-+PJ!@m]*"
stringArray0[2] = "defects4j.instrumentation.enabled"
stringArray0[3] = "user.country"
stringArray0[4] = "G)YI\"uB*Q6Gd%"
stringArray0[5] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("g&'!o.\"Q6c-+PJ!@m]*", stringArray0, stringArray0)

# Test 21
# --- translated method: test21 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0)

# Test 455
# --- translated method: test455 ---
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "Od`x*jq43Bs"
int0 = StringUtils.lastIndexOfAny("", stringArray0)
string0 = StringUtils.overlay("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")), "SecurityException occurred during 1.6 backcompat code", 0, 0)
boolean0 = StringUtils.isAlpha("<C^bX")
string1 = StringUtils.substringAfterLast("", "SecurityException occurred during 1.6 backcompat code")
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "java.awt.graphicsenv"
stringArray1[1] = ""
stringArray1[2] = "<C^bX"
stringArray1[3] = ""
stringArray1[4] = "<C^bX"
stringArray1[5] = "SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[6] = "SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[7] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 8
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")), stringArray0, stringArray1)

# Test 3
# --- translated method: test3_dup1 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Windows", stringArray0, stringArray0)

# Test 2677
# --- translated method: test2677 ---
stringArray0 = StringUtils.splitByCharacterType(";x=4*Xd")
boolean0 = StringUtils.isWhitespace(" L@OP^R^7UKzW")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "[Defects4J_BugReport_Violation]"
stringArray1[1] = ";x=4*Xd"
stringArray1[2] = "[Nj&=H{1)N}L"
stringArray1[3] = "java.vm.version"
stringArray1[4] = ";x=4*Xd"
stringArray1[5] = "sgrRi`"
stringArray1[6] = "[Defects4J_BugReport_Violation]"
stringArray1[7] = "?{l*a7oLTI=eW{jl<"
stringArray1[8] = "IllegalArgumentException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: java.vm.version
StringUtils.replaceEachRepeatedly("java.vm.version", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1670
# --- translated method: test1670 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = "vOqT!"
string1 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "4"
stringArray1[1] = "voqt!"
stringArray1[2] = "voqt!"
stringArray1[3] = "voqt!"
stringArray1[4] = "vOqT!"
stringArray1[5] = "voqt!"
stringArray1[6] = "voqt!"
stringArray1[7] = "voqt!"
stringArray1[8] = "vOqT!"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: vOqT!
StringUtils.replaceEachRepeatedly("vOqT!", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1283
# --- translated method: test1283 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
stringArray0[5] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 897
# --- translated method: test897 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2362
# --- translated method: test2362 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1633
# --- translated method: test1633 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 2976
# --- translated method: test2976 ---
string0 = StringUtils.mid("SecurityException occurred during 1.6 backcompat code", (-3356), (-3356))
string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = None
stringArray0[1] = "fCLIxil-?T?G~:|2of"
stringArray0[2] = ""
stringArray1 = StringUtils.stripAll(stringArray0, "A`1ak")
stringArray2 = StringUtils.splitByCharacterTypeCamelCase("U7DL{{AyFxI*lA")
boolean0 = StringUtils.isAlphanumericSpace("_pjlmcxgqqxpi'p_e& *orlvi!                               ")
string2 = StringUtils.reverseDelimited("java.vm.name", 'v')
int0 = StringUtils.indexOfAnyBut(" vs ", "Index: ")
string3 = StringUtils.replaceEach("_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray2, stringArray2)
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                                *orlvi!", "")
stringArray3 = JArray(JClass("java.lang.String"))(3)
stringArray3[0] = "Index: "
stringArray3[1] = "_pjlmcxgqqxpi'p_e&                               *orlvi! "
stringArray3[2] = "U7DL{{AyFxI*lA"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 3 vs 10
StringUtils.replaceEach("_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray3, stringArray2)

# Test 2507
# --- translated method: test2507 ---
boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=")
int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6i5")
boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=")
string0 = ""
string1 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "yNAdI_>43VP?$zPrV="
stringArray0[2] = "yNAdI_>43VP?$zPrV="
stringArray0[3] = "qN=6i5"
stringArray0[4] = ""
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "j}7jqop<gaeormalizer"
stringArray1[1] = "j}7jqop<gaeormalizer"
stringArray1[2] = ""
stringArray1[3] = ""
stringArray1[4] = ""
stringArray1[5] = "qN=6i5"
stringArray1[6] = ""
stringArray1[7] = "[Defects4J_BugReport_Violation]"
stringArray1[8] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 9
StringUtils.replaceEach("qZ:hlU}P", stringArray0, stringArray1)

# Test 2315
# --- translated method: test2315 ---
string0 = "lzMFnC?P"
string1 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
stringArray0[4] = "lzMFnC?P"
stringArray0[5] = "lzMFnC?P"
stringArray0[6] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[8] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: SecurityException occurred during 1.6 backcompat code
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2246
# --- translated method: test2246 ---
boolean0 = StringUtils.containsOnly(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=")
boolean1 = StringUtils.isWhitespace("qrt6")
string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "boolean")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = "qZ:hlU}P"
stringArray0[2] = "j}7jqop<gaeormalizer"
stringArray0[3] = "4"
stringArray0[4] = "qrt6"
stringArray0[5] = None
stringArray0[6] = "[Defects4J_BugReport_Violation]"
stringArray0[7] = None
stringArray0[8] = "yNAdI_>43VP?$zPrV="
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "4"
stringArray1[1] = "[Defects4J_BugReport_Violation]"
stringArray2 = JArray(JClass("java.lang.String"))(1)
stringArray2[0] = "apBXvK"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 1
StringUtils.replaceEach("apBXvK", stringArray1, stringArray2)

# Test 1499
# --- translated method: test1499 ---
string0 = StringUtils.strip("`=_r+'=X#", "")
string1 = StringUtils.replaceOnce("", "jhTj49", "`=_r+'=X#")
boolean0 = StringUtils.containsAny("user.dir", "")
string2 = StringUtils.defaultString("g(|@*BRwe", ">TCj)SM-qlAe^")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "g(|@*BRwe"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = "-sHrv |{gk_iKT,#"
stringArray0[3] = ""
stringArray0[4] = "[Defects4J_BugReport_Violation]"
stringArray0[5] = "`=_r+'=X#"
stringArray0[6] = "`=_r+'=X#"
stringArray0[7] = ">TCj)SM-qlAe^"
stringArray0[8] = ""
string3 = StringUtils.replaceEachRepeatedly("C%", stringArray0, stringArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: g(|@*BRwe
StringUtils.replaceEachRepeatedly("g(|@*BRwe", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2288
# --- translated method: test2288 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 2482
# --- translated method: test2482 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 2634
# --- translated method: test2634 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("voqt!", stringArray1, stringArray1)

# Test 2814
# --- translated method: test2814 ---
int0 = (-3356)
string0 = StringUtils.uncapitalize("A`1ak")
string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray1 = StringUtils.stripAll(stringArray0, "gm#dfM")
stringArray2 = StringUtils.splitByCharacterTypeCamelCase("org.apache.commons.lang3.ClassUtils")
boolean0 = StringUtils.isAlphanumericSpace("A`1ak")
char0 = 'v'
string2 = StringUtils.reverseDelimited("The String must not be empty", 'v')
int1 = StringUtils.indexOfAnyBut("org.apache.commons.lang3.CharUtils", "The String must not be empty")
string3 = "$qwxB5g2_R?n?"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 11 vs 3
StringUtils.replaceEach("$qwxB5g2_R?n?", stringArray2, stringArray0)

# Test 1937
# --- translated method: test1937 ---
string0 = "x=4*d"
stringArray0 = StringUtils.splitByCharacterType("x=4*d")
string1 = StringUtils.getCommonPrefix(stringArray0)
stringArray1 = JArray(JClass("java.lang.String"))(13)
stringArray1[0] = "java.text.Normalizer$Form"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 13
StringUtils.replaceEach("java.text.Normalizer$Form", stringArray0, stringArray1)

# Test 1607
# --- translated method: test1607 ---
boolean0 = StringUtils.containsOnly(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=")
boolean1 = StringUtils.isWhitespace("qrt6")
string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "r,{w/NxSBBIAzPC")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = "qZ:hlU}P"
stringArray0[2] = "j}7jqop<gaeormalizer"
stringArray0[3] = "4"
stringArray0[4] = "qrt6"
stringArray0[5] = None
stringArray0[6] = "r,{w/NxSBBIAzPC"
stringArray0[7] = None
stringArray0[8] = "yNAdI_>43VP?$zPrV="
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "4"
stringArray1[1] = "r,{w/NxSBBIAzPC"
stringArray1[2] = "defects4j.instrumentation.enabled"
stringArray1[3] = "4"
stringArray1[4] = "qrt6"
stringArray1[5] = "qN=6s:"
stringArray1[6] = "4"
string1 = "icFx,yRoF4qaZ*:"
stringArray1[7] = "icFx,yRoF4qaZ*:"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 8
StringUtils.replaceEach("r,{w/NxSBBIAzPC", stringArray0, stringArray1)

# Test 1142
# --- translated method: test1142 ---
boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=")
int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6s:")
boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=")
string0 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "yNAdI_>43VP?$zPrV="
stringArray0[2] = "yNAdI_>43VP?$zPrV="
stringArray0[3] = "qN=6s:"
stringArray0[4] = ""
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "j}7jqop<gaeormalizer"
stringArray1[1] = "j}7jqop<gaeormalizer"
stringArray1[2] = ""
stringArray1[3] = ""
stringArray1[4] = ""
stringArray1[5] = "qN=6s:"
stringArray1[6] = ""
stringArray1[7] = "[Defects4J_BugReport_Violation]"
stringArray1[8] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 9
StringUtils.replaceEach("qZ:hlU}P", stringArray0, stringArray1)

# Test 1565
# --- translated method: test1565 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 3414
# --- translated method: test3414 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 2287
# --- translated method: test2287 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "..."
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("...", stringArray0, stringArray0)

# Test 3398
# --- translated method: test3398 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 2134
# --- translated method: test2134 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 24
# --- translated method: test24 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 3213
# --- translated method: test3213 ---
string0 = StringUtils.defaultString("m2KKM:2&m5U", "F$3nm^uk+lWWBMAz")
string1 = StringUtils.right("IllegalAccessException occurred during 1.6 backcompat code", (-2533))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = "F$3nm^uk+lWWBMAz"
stringArray0[3] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[4] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[5] = "F$3nm^uk+lWWBMAz"
stringArray0[6] = "F$3nm^uk+lWWBMAz"
stringArray0[7] = "`+[M"
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "m2KKM:2&m5U"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 1
StringUtils.replaceEach("F$3nm^uk+lWWBMAz", stringArray0, stringArray1)

# Test 1736
# --- translated method: test1736 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 2884
# --- translated method: test2884 ---
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[4] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 1527
# --- translated method: test1527 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.defaultString("+)", "1x\u0000")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "1x\u0000"
stringArray1[1] = ",^/k"
stringArray1[2] = "+)"
stringArray1[3] = "+)"
stringArray1[4] = "1x\u0000"
stringArray1[5] = "+)"
stringArray1[6] = "1x\u0000"
stringArray1[7] = "1x\u0000"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 4 vs 8
StringUtils.replaceEach("+)", stringArray0, stringArray1)

# Test 900
# --- translated method: test900 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "+7 Z,W6b")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "+7 Z,W6b"
int1 = StringUtils.countMatches("kDh8L", "TG<52NMz?")
int2 = StringUtils.indexOfAnyBut("+7 Z,W6b", "u27;%9/<ijD_U(JlV|c!]}Tg")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("+7 Z,W6b", stringArray0, stringArray0)

# Test 1013
# --- translated method: test1013 ---
string0 = StringUtils.trimToNull("ZG]'d=3w!G4~cQ.")
stringArray0 = JArray(JClass("java.lang.String"))(23)
stringArray0[0] = "<z)akpRvuq-/;"
stringArray0[1] = "ZG]'d=3w!G4~cQ."
stringArray0[2] = "<z)akpRvuq-/;"
stringArray0[3] = "ZG]'d=3w!G4~cQ."
stringArray0[0] = "ZG]'d=3w!G4~cQ."
stringArray0[5] = "ZG]'d=3w!G4~cQ."
stringArray0[6] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("<z)akpRvuq-/;", stringArray0, stringArray0)

# Test 315
# --- translated method: test315 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("voqt!", stringArray1, stringArray1)

# Test 723
# --- translated method: test723 ---
string0 = StringUtils.defaultString("C=", "R")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "C="
stringArray0[1] = "C="
stringArray0[2] = "R"
stringArray0[3] = "R"
stringArray0[4] = "R"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("C=", stringArray0, stringArray0)

# Test 1089
# --- translated method: test1089 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 1446
# --- translated method: test1446 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 140
# --- translated method: test140 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("[Defects4J_BugReport_Violation]", stringArray0, stringArray0)

# Test 680
# --- translated method: test680 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[1] = None
string1 = "Q2lV\\"
int1 = StringUtils.countMatches(stringArray0[0], "Q2lV")
string2 = "x69/X\\z6"
int2 = StringUtils.indexOfAnyBut("x69/Xz6", stringArray0[1])
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 2
StringUtils.replaceEach("Q2lV", stringArray0, stringArray1)

# Test 39
# --- translated method: test39 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 1247
# --- translated method: test1247 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1319
# --- translated method: test1319 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "jhTj49"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("jhTj49", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1201
# --- translated method: test1201 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1007
# --- translated method: test1007 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "java.class.pathvk_H"
string0 = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "java.class.pathvk_H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: java.class.pathvk_H
StringUtils.replaceEachRepeatedly("java.class.pathvk_H", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1134
# --- translated method: test1134 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(3)
stringArray1[0] = "_cnl`\u0003ye.wrk"
stringArray1[1] = "The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[2] = "?)HYZ.-a*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 3
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)

# Test 546
# --- translated method: test546 ---
stringArray0 = Locale.getISOLanguages()
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 155
# --- translated method: test155 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 9
StringUtils.replaceEach("voqt!", stringArray0, stringArray1)

# Test 95
# --- translated method: test95 ---
string0 = "_m0lQgfp+>lJK"
int0 = StringUtils.countMatches("_m0lQgfp+>lJK", "_m0lQgfp+>lJK")
int1 = (-483)
string1 = StringUtils.substring("_m0lQgfp+>lJK", 13, (-483))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "_m0lQgfp+>lJK"
stringArray0[1] = "_m0lQgfp+>lJK"
stringArray0[2] = "_m0lQgfp+>lJK"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: _m0lQgfp+>lJK
StringUtils.replaceEachRepeatedly("_m0lQgfp+>lJK", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 899
# --- translated method: test899 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "`=_r+'=X#"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: `=_r+'=X#
StringUtils.replaceEachRepeatedly("`=_r+'=X#", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 1134
# --- translated method: test1134 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(3)
stringArray1[0] = "_cnl`\u0003ye.wrk"
stringArray1[1] = "The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[2] = "?)HYZ.-a*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 3
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)

# Test 155
# --- translated method: test155 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 9
StringUtils.replaceEach("voqt!", stringArray0, stringArray1)

# Test 18
# --- translated method: test18_dup1 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 4714
# --- translated method: test4714 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 3260
# --- translated method: test3260 ---
stringArray0 = JArray(JClass("java.lang.String"))(11)
stringArray0[0] = ", Length: "
stringArray0[1] = ", Length: "
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach(", Length: ", stringArray0, stringArray0)

# Test 5382
# --- translated method: test5382 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "4nr"
stringArray1 = JArray(JClass("java.lang.String"))(5)
stringArray1[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("4nr", stringArray0, stringArray1)

# Test 3823
# --- translated method: test3823 ---
string0 = "jav/.vesion"
string1 = StringUtils.replaceChars("jav/.vesion", "jav/.vesion", "ode")
string2 = "uqEM,TmiSbhm)G;N#"
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "jav/.vesion"
stringArray0[1] = "ode"
stringArray0[2] = "jav/.vesion"
stringArray0[3] = "ode"
stringArray0[3] = "jav/.vesion"
stringArray0[5] = "odee"
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "jav/.vesion"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 1
StringUtils.replaceEach("uqEM,TmiSbhm)G;N#", stringArray0, stringArray1)

# Test 2926
# --- translated method: test2926 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[3] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("Minimum abbreviation width is 4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3132
# --- translated method: test3132 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.INDEX_NOT_FOUND
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[23] = "6backcompatcode"
stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5691
# --- translated method: test5691 ---
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5060
# --- translated method: test5060 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*
StringUtils.replaceEachRepeatedly("N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3132
# --- translated method: test3132 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.INDEX_NOT_FOUND
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[23] = "6backcompatcode"
stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5691
# --- translated method: test5691 ---
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5060
# --- translated method: test5060 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*
StringUtils.replaceEachRepeatedly("N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 147
# --- translated method: test147 ---
string0 = StringUtils.removeEndIgnoreCase("d^Ug_", "d^Ug_")
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("d^Ug_", "d^Ug_", (-2171))
treeSet0 = TreeSet()
boolean0 = treeSet0.add("d^Ug_")
boolean1 = treeSet0.contains("")
boolean2 = treeSet0.add("d^Ug_")
priorityQueue0 = PriorityQueue((SortedSet<? extends String>) treeSet0)
boolean3 = priorityQueue0.add("d^Ug_")
boolean4 = priorityQueue0.add("")
string1 = StringUtils.join((Iterable<?>) priorityQueue0, "")
stringArray1 = StringUtils.splitPreserveAllTokens("d^Ug_", "d^Ug_", 0)
stringArray2 = StringUtils.split("java.vm.specification.name", '{')
stringArray3 = StringUtils.stripAll(stringArray1, "")
string2 = StringUtils.reverse(")S+r6$")
boolean5 = StringUtils.endsWithIgnoreCase("d^Ug_d^Ug_", "")
charArray0 = new char[7]
charArray0[0] = '{'
charArray0[1] = '{'
charArray0[2] = '{'
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 1
StringUtils.replaceEachRepeatedly("r", stringArray1, stringArray2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4309
# --- translated method: test4309 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "em,tmisbhh(cs~u"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: em,tmisbhh(cs~u
StringUtils.replaceEachRepeatedly("em,tmisbhh(cs~u", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 3
# --- translated method: test3 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
stringArray0[5] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2680
# --- translated method: test2680 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("4nr", stringArray0, stringArray0)

# Test 2316
# --- translated method: test2316 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[3] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1910
# --- translated method: test1910 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[3] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18_dup2 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 2680
# --- translated method: test2680 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("4nr", stringArray0, stringArray0)

# Test 2289
# --- translated method: test2289 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 3084
# --- translated method: test3084 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "Nxg$Ac6"
stringArray0[1] = "Nxg$Ac6"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("Nxg$Ac6", stringArray0, stringArray0)

# Test 3882
# --- translated method: test3882 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("x4", stringArray0, stringArray0)

# Test 4551
# --- translated method: test4551 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[0] = "defects4j.instr)mentation.enabled"
stringArray0[1] = "defects4j.instr)mentation.enabled"
stringArray0[2] = "defects4j.instr)mentation.enabled"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("defects4j.instr)mentation.enabled", stringArray0, stringArray0)

# Test 4324
# --- translated method: test4324 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[8] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5125
# --- translated method: test5125 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 4914
# --- translated method: test4914 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2073
# --- translated method: test2073 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.equalsIgnoreCase("lzMFnC?P", "lzMFnC?P")
string1 = " is less than 0: "
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
string2 = "p!~SX ~Bo8p33j{ zn"
stringArray0[1] = "p!~SX ~Bo8p33j{ zn"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = " is less than 0: "
stringArray0[4] = " is less than 0: "
stringArray0[5] = " is less than 0: "
stringArray0[6] = "lzMFnC?P"
stringArray0[7] = "4y3aCbTPgZEcn"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0:  is less than 0:
StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 4451
# --- translated method: test4451 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isAlphanumeric("lzMFnC?P")
string1 = " is less than 0: "
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = " is less than 0: "
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = " is less than 0: "
stringArray0[4] = " is less than 0: "
stringArray0[5] = " is less than 0: "
stringArray0[6] = "lzMFnC?P"
stringArray0[7] = "4y3aCbTPgZEcn"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0:  is less than 0:
StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1)

# Test 2073
# --- translated method: test2073 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.equalsIgnoreCase("lzMFnC?P", "lzMFnC?P")
string1 = " is less than 0: "
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
string2 = "p!~SX ~Bo8p33j{ zn"
stringArray0[1] = "p!~SX ~Bo8p33j{ zn"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = " is less than 0: "
stringArray0[4] = " is less than 0: "
stringArray0[5] = " is less than 0: "
stringArray0[6] = "lzMFnC?P"
stringArray0[7] = "4y3aCbTPgZEcn"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0:  is less than 0:
StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 4451
# --- translated method: test4451 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isAlphanumeric("lzMFnC?P")
string1 = " is less than 0: "
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = " is less than 0: "
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = " is less than 0: "
stringArray0[4] = " is less than 0: "
stringArray0[5] = " is less than 0: "
stringArray0[6] = "lzMFnC?P"
stringArray0[7] = "4y3aCbTPgZEcn"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0:  is less than 0:
StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1)

# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1)

# Test 43
# --- translated method: test43 ---
int0 = StringUtils.indexOf("fGA:s", JObject(None, JClass("java.lang.String")), 0)
boolean0 = StringUtils.isAlphanumeric("fGA:s")
string0 = StringUtils.substring("user.home", 0)
string1 = "@|~z _9wS"
string2 = StringUtils.substring("@|~z _9wS", (-1))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "S"
stringArray0[1] = "fGA:s"
stringArray0[2] = "user.home"
string3 = "normalize"
stringArray0[3] = "normalize"
stringArray0[4] = "user.home"
stringArray0[5] = "QJ+Akn48{QqU9pdf7"
stringArray0[6] = "user.home"
stringArray0[7] = "@|~z _9wS"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: QJ+Akn48{QqU9pdf7
StringUtils.replaceEachRepeatedly("QJ+Akn48{QqU9pdf7", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 18
# --- translated method: test18_dup3 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 2117
# --- translated method: test2117 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 4359
# --- translated method: test4359 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("TJ", stringArray0, stringArray0)

# Test 3932
# --- translated method: test3932 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "W"
stringArray0[4] = "W"
stringArray1[2] = "W"
stringArray1[3] = "W"
stringArray1[4] = "W"
stringArray1[5] = "W"
stringArray1[6] = "W"
stringArray1[7] = "W"
stringArray1[8] = "W"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("W", stringArray1, stringArray0)

# Test 4006
# --- translated method: test4006 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "W"
stringArray1[1] = "W"
stringArray1[2] = "W"
stringArray1[3] = "W"
stringArray1[4] = "W"
stringArray1[5] = "W"
stringArray1[6] = "W"
stringArray1[7] = "W"
stringArray1[8] = "W"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("W", stringArray1, stringArray0)

# Test 30
# --- translated method: test30 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("voqt!", stringArray1, stringArray1)

# Test 4058
# --- translated method: test4058 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "K6yNx*T<5FBxP_"
stringArray0[1] = "K6yNx*T<5FBxP_"
stringArray0[2] = "K6yNx*T<5FBxP_"
stringArray0[3] = "K6yNx*T<5FBxP_"
stringArray0[4] = "K"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("K", stringArray0, stringArray0)

# Test 4007
# --- translated method: test4007 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 4298
# --- translated method: test4298 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 4100
# --- translated method: test4100 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 2529
# --- translated method: test2529 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "K6yNx*T<5FBxP_"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 1
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3156
# --- translated method: test3156 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "K6yNx*T<5FBxP_"
stringArray0[1] = "K6yNx*T<5FBxP_"
stringArray0[2] = "K6yNx*T<5FBxP_"
stringArray0[3] = "K6yNx*T<5FBxP_"
stringArray0[4] = "K"
stringArray0[5] = "K"
stringArray0[6] = "Cannot get the toString of a None identity"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: K6yNx*T<5FBxP_
StringUtils.replaceEachRepeatedly("K6yNx*T<5FBxP_", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2630
# --- translated method: test2630 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4522
# --- translated method: test4522 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2210
# --- translated method: test2210 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceChars("voqt!", "voqt!", "voqt!")
int0 = StringUtils.countMatches("Nsn&h", "4")
int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: DBSDPO4@',-
StringUtils.replaceEachRepeatedly("DBSDPO4@',-", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2880
# --- translated method: test2880 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "K6yNx*T<5FBxP_"
stringArray0[1] = "K6yNx*T<5FBxP_"
stringArray0[2] = "K6yNx*T<5FBxP_"
stringArray0[3] = "K"
stringArray0[4] = "K"
stringArray0[5] = "K"
stringArray0[6] = "java.io.tmpdir"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: K6yNx*T<5FBxP_
StringUtils.replaceEachRepeatedly("K6yNx*T<5FBxP_", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3385
# --- translated method: test3385 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("lzMFnC?P", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4649
# --- translated method: test4649 ---
string0 = "v"
string1 = StringUtils.removeEnd("v", "v")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "p{InCombiningDiacriticalMarks}+"
stringArray0[2] = ""
stringArray0[3] = "p{InCombiningDiacriticalMarks}+"
stringArray0[4] = "v"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: p{InCombiningDiacriticalMarks}+
StringUtils.replaceEachRepeatedly("p{InCombiningDiacriticalMarks}+", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4571
# --- translated method: test4571 ---
stringArray0 = Locale.getISOLanguages()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
StringUtils.replaceEachRepeatedly("InvocationTargetException occurred during 1.6 backcompat codehQU^Q", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3226
# --- translated method: test3226 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(3)
stringArray1[0] = "6g"
stringArray1[1] = "peo"
stringArray1[2] = "Z"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 3
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1783
# --- translated method: test1783 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: DBSDPO4@',-
StringUtils.replaceEachRepeatedly("DBSDPO4@',-", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 960
# --- translated method: test960 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "`cMAqS"
stringArray0[1] = "`cMAqS"
stringArray0[2] = "`cMAqS"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: `cMAqS
StringUtils.replaceEachRepeatedly("`cMAqS", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 727
# --- translated method: test727 ---
string0 = StringUtils.trimToNull("WXo")
string1 = StringUtils.substringBefore("WXo", "")
boolean0 = StringUtils.startsWithIgnoreCase("", "WXo")
class0 = JClass("java.lang.String")
serviceLoader0 = ServiceLoader.loadInstalled(class0)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "java.ext.dirs"
stringArray0[2] = ""
stringArray0[3] = "WXo"
stringArray0[4] = " "
stringArray0[5] = "java.ext.dirs"
stringArray0[6] = "WXo"
stringArray0[7] = "WXo"
stringArray0[8] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: java.ext.dirs
StringUtils.replaceEachRepeatedly("java.ext.dirs", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 683
# --- translated method: test683 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
stringArray1 = StringUtils.split(";h", JObject(None, JClass("java.lang.String")), 0)
stringArray2 = JArray(JClass("java.lang.String"))(9)
stringArray2[0] = ",ZJl1Q"
stringArray2[1] = "_pjlmcxgqqxpi'p_e&     *orlvi!                           "
stringArray2[2] = "_pjlmcxgqqxpi'p_e&     *orlvi!                           "
stringArray2[3] = None
stringArray2[4] = "jhTj49"
stringArray2[5] = ";"
stringArray2[6] = ";h"
stringArray2[7] = ";h"
stringArray2[8] = "`=_r+'=X#"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 9
StringUtils.replaceEachRepeatedly(",ZJl1Q", stringArray1, stringArray2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 181
# --- translated method: test181 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string0 = StringUtils.removeEndIgnoreCase("3R]3cabe", "3R]3cabe")
stringArray0 = JArray(JClass("java.lang.String"))(0)
string1 = StringUtils.replaceEachRepeatedly("3R]3cabe", stringArray0, stringArray0)
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# 1059
StringUtils.join((Object[]) stringArray0, '[', 1059, 2043)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
string0 = StringUtils.rightPad("`cMAqS", (-1274), "R9n#Vt=Z`Vd5g+N")
string1 = StringUtils.removeEnd("8!", "")
string2 = StringUtils.chomp("Z")
stack0 = Stack()
listIterator0 = stack0.listIterator()
string3 = StringUtils.join((Iterator<?>) listIterator0, "`cMAqS")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "g |o{]A:"
stringArray0[1] = "Z"
stringArray0[2] = "Z"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: g |o{]A:
StringUtils.replaceEachRepeatedly("g |o{]A:", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 3
# --- translated method: test3 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
stringArray0[5] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2612
# --- translated method: test2612 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
string0 = StringUtils.rightPad("`cMAqS", (-1274), "R9n#Vt=Z`Vd5g+N")
string1 = StringUtils.removeEnd("8!", "")
string2 = StringUtils.chomp("Z")
stack0 = Stack()
listIterator0 = stack0.listIterator()
string3 = StringUtils.join((Iterator<?>) listIterator0, "`cMAqS")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "g |o{]A:"
stringArray0[1] = "Z"
stringArray0[2] = "Z"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: g |o{]A:
StringUtils.replaceEachRepeatedly("g |o{]A:", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 18
# --- translated method: test18_dup4 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 3061
# --- translated method: test3061 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5139
# --- translated method: test5139 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(41)
stringArray0[0] = "+7 Z,W6b"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("+7 Z,W6b", stringArray0, stringArray0)

# Test 3163
# --- translated method: test3163 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "U3Ga_d1RB8&!e;ZyC|g"
stringArray0[1] = "V6spelNX2/]*Q"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("V6spelNX2/]*Q", stringArray0, stringArray0)

# Test 4200
# --- translated method: test4200 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
string1 = StringUtils.trimToNull("lzMFnC?P")
string2 = StringUtils.stripStart("M>", " vs .language")
stringArray0 = JArray(JClass("java.lang.String"))(22)
stringArray0[0] = "securityexception occurred during 1.6 backcompat code"
stringArray0[3] = "M>"
stringArray1 = StringUtils.stripAll(stringArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("M>", stringArray0, stringArray1)

# Test 5658
# --- translated method: test5658 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 5439
# --- translated method: test5439 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5800
# --- translated method: test5800 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
string0 = ""
string1 = "Minimum abbreviation width with offset is 7"
stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7")
string2 = StringUtils.rightPad("", 225)
string3 = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 1
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1)

# Test 5889
# --- translated method: test5889 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3771
# --- translated method: test3771 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("6backcompatcode", stringArray0, stringArray0)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5613
# --- translated method: test5613 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3386
# --- translated method: test3386 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 4672
# --- translated method: test4672 ---
int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4))
string0 = StringUtils.repeat("6backcompatcodek|", JObject(None, JClass("java.lang.String")), (-4))
string1 = "\\u000"
string2 = StringUtils.replaceChars(string1, 'J', 'J')
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = None
stringArray0[1] = "H!>r9:CZV7"
stringArray0[2] = "6backcompatcodek|"
stringArray0[3] = None
stringArray0[4] = string2
stringArray0[5] = "z;UH"
stringArray0[6] = "6backcompatcodek|"
stringArray0[7] = string2
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "6backcompatcodek|"
stringArray1[1] = string1
stringArray1[2] = string2
stringArray1[3] = "z;UH"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 4
StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2331
# --- translated method: test2331 ---
charArray0 = new char[8]
charArray0[0] = ')'
charArray0[1] = 'Y'
charArray0[3] = ''
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = " +"
stringArray0[1] = "Strings must not be None"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = " "
stringArray1[1] = " +"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: Strings must not be null
StringUtils.replaceEachRepeatedly("Strings must not be None", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 366
# --- translated method: test366 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = "GMh=1.*"
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "GMh=1.*"
stringArray0[1] = "q5H{U('*:iept"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: GMh=1.*
StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 263
# --- translated method: test263 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = None
stringArray1[1] = string1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 2
StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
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
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Strings must not be null
StringUtils.getLevenshteinDistance("6n", JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 3
# --- translated method: test3 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
stringArray0[3] = "x4"
stringArray0[4] = None
stringArray0[5] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2101
# --- translated method: test2101 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5800
# --- translated method: test5800 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
string0 = ""
string1 = "Minimum abbreviation width with offset is 7"
stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7")
string2 = StringUtils.rightPad("", 225)
string3 = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 1
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1)

# Test 3771
# --- translated method: test3771 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("6backcompatcode", stringArray0, stringArray0)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5613
# --- translated method: test5613 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3386
# --- translated method: test3386 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 4672
# --- translated method: test4672 ---
int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4))
string0 = StringUtils.repeat("6backcompatcodek|", JObject(None, JClass("java.lang.String")), (-4))
string1 = "\\u000"
string2 = StringUtils.replaceChars(string1, 'J', 'J')
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = None
stringArray0[1] = "H!>r9:CZV7"
stringArray0[2] = "6backcompatcodek|"
stringArray0[3] = None
stringArray0[4] = string2
stringArray0[5] = "z;UH"
stringArray0[6] = "6backcompatcodek|"
stringArray0[7] = string2
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "6backcompatcodek|"
stringArray1[1] = string1
stringArray1[2] = string2
stringArray1[3] = "z;UH"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 4
StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2331
# --- translated method: test2331 ---
charArray0 = new char[8]
charArray0[0] = ')'
charArray0[1] = 'Y'
charArray0[3] = ''
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = " +"
stringArray0[1] = "Strings must not be None"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = " "
stringArray1[1] = " +"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: Strings must not be null
StringUtils.replaceEachRepeatedly("Strings must not be None", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 366
# --- translated method: test366 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = "GMh=1.*"
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "GMh=1.*"
stringArray0[1] = "q5H{U('*:iept"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: GMh=1.*
StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 263
# --- translated method: test263 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = None
stringArray1[1] = string1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 2
StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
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
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Strings must not be null
StringUtils.getLevenshteinDistance("6n", JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5613
# --- translated method: test5613 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3386
# --- translated method: test3386 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 4672
# --- translated method: test4672 ---
int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4))
string0 = StringUtils.repeat("6backcompatcodek|", JObject(None, JClass("java.lang.String")), (-4))
string1 = "\\u000"
string2 = StringUtils.replaceChars(string1, 'J', 'J')
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = None
stringArray0[1] = "H!>r9:CZV7"
stringArray0[2] = "6backcompatcodek|"
stringArray0[3] = None
stringArray0[4] = string2
stringArray0[5] = "z;UH"
stringArray0[6] = "6backcompatcodek|"
stringArray0[7] = string2
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "6backcompatcodek|"
stringArray1[1] = string1
stringArray1[2] = string2
stringArray1[3] = "z;UH"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 4
StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2331
# --- translated method: test2331 ---
charArray0 = new char[8]
charArray0[0] = ')'
charArray0[1] = 'Y'
charArray0[3] = ''
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = " +"
stringArray0[1] = "Strings must not be None"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = " "
stringArray1[1] = " +"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: Strings must not be null
StringUtils.replaceEachRepeatedly("Strings must not be None", stringArray1, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 366
# --- translated method: test366 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = "GMh=1.*"
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "GMh=1.*"
stringArray0[1] = "q5H{U('*:iept"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: GMh=1.*
StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 263
# --- translated method: test263 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = None
stringArray1[1] = string1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 2
StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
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
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Strings must not be null
StringUtils.getLevenshteinDistance("6n", JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0)

# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0)

# Test 366
# --- translated method: test366 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = "GMh=1.*"
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "GMh=1.*"
stringArray0[1] = "q5H{U('*:iept"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
# TimeToLive of -1 is less than 0: GMh=1.*
StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 263
# --- translated method: test263 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = None
stringArray1[1] = string1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 2
StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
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
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Strings must not be null
StringUtils.getLevenshteinDistance("6n", JObject(None, JClass("java.lang.String")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = StringUtils.EMPTY
stringArray0 = JArray(JClass("java.lang.String"))(20)
stringArray0[0] = ""
stringArray0[1] = "a"
stringArray0[2] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)

# Test 18
# --- translated method: test18_dup5 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringUtils.replaceEach("jhTj49", stringArray0, stringArray0)
