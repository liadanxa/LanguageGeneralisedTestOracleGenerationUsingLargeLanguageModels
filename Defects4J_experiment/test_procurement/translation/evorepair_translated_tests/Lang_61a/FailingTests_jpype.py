# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_61a\FailingTests.java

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
from java.nio import Buffer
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
from java.util import Comparator
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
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

# Test 5062
# --- translated method: test5062 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder0.append(JDouble(1))
strBuilder3 = strBuilder0.setLength(7)
strBuilder4 = StrBuilder("org.apache.commons.lang.text.StrBuilder")
writer0 = strBuilder4.asWriter()
string0 = strBuilder1.leftString(1766)
int0 = strBuilder1.hashCode()
strBuilder5 = strBuilder0.append((-373.5))
strBuilder6 = strBuilder2.appendPadding(97, ')')
int1 = strBuilder1.indexOf("{8~|^yL<{<Ag`,g", 1766)
charArray0 = new char[7]
charArray0[0] = ')'
charArray0[1] = ')'
charArray0[2] = ')'
charArray0[3] = ')'
charArray0[4] = ')'
charArray0[5] = ')'
charArray0[6] = ')'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 481
strBuilder5.insert(481, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5200
# --- translated method: test5200 ---
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d")
strBuilder2 = strBuilder0.append(0.0)
strBuilder3 = strBuilder2.append((JLong(-1619)))
writer0 = strBuilder2.asWriter()
strBuilder4 = strBuilder0.append((-1.0))
writer1 = strBuilder0.asWriter()
strBuilder5 = strBuilder1.deleteFirst("iE/)'sE1XUSC>2[x/d")
strBuilder6 = strBuilder5.trim()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(31, 31, "iE/)'sE1XUSC>2[x/d")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4648
# --- translated method: test4648 ---
strBuilder0 = StrBuilder("-!RdDM ~/pd}<")
string0 = strBuilder0.leftString(5)
strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}<")
strBuilder2 = strBuilder1.append("-!RdD")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.deleteAll("-!RdDM ~/pd}<")

# Test 4357
# --- translated method: test4357 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strMatcher0 = StrMatcher.commaMatcher()
strBuilder3 = strBuilder1.replace(strMatcher0, "JFloat(0)(rmu/ei", 4, 4, 2067)
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2545
# --- translated method: test2545 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2379
# --- translated method: test2379 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = StrBuilder("ws")
strBuilder3 = strBuilder1.deleteAll("ws")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15
# --- translated method: test15 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2993
# --- translated method: test2993 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4804
# --- translated method: test4804 ---
strBuilder0 = StrBuilder(3374)
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charBuffer0 = CharBuffer.allocate(340)
writer0 = strBuilder_StrBuilderWriter0.append(JObject(charBuffer0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("")
int1 = strBuilder0.indexOf("java.class.version", 57)
strBuilder1 = StrBuilder(1185)
strBuilder2 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 33
strBuilder2.insert(33, JDouble(0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4593
# --- translated method: test4593 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
string0 = "*it5jM\\uhk!D "
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject(string0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("?s W")
strBuilder2 = strBuilder0.deleteAll(string0)
strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_")
strMatcher_CharMatcher0 = CharMatcher('l')
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 953
strBuilder4.charAt(953)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3786
# --- translated method: test3786 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
int0 = strBuilder1.indexOf("&", 2)
strBuilder2 = StrBuilder(445)
strBuilder3 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4
strBuilder3.insert(4, JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3752
# --- translated method: test3752 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('%')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
int0 = strBuilder3.indexOf(JObject(None, JClass("java.lang.String")), (-1648))
strBuilder4 = StrBuilder(445)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1799
# --- translated method: test1799 ---
strBuilder0 = StrBuilder()
stringBuffer0 = StringBuffer("`")
strBuilder1 = StrBuilder("end < start")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll_original("end < start")
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1149
# --- translated method: test1149 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9")
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf("M+%S9")
strBuilder2 = strBuilder1.deleteCharAt(0)
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE)
} catch(Throwable t) {
verifyOracleException(t)

# Test 699
# --- translated method: test699 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", JObject(None, JClass("java.lang.String")))
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 290
# --- translated method: test290 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('0')
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[7]
charArray0[0] = '0'
charArray0[1] = '0'
charArray0[2] = '0'
charArray0[3] = '0'
char0 = 'I'
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder_StrBuilderWriter0.append(JObject(stringBuffer0, JClass("CharSequence")))
charArray0[4] = 'I'
charArray0[5] = '0'
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
string0 = "os.name"
int0 = strBuilder1.indexOf("os.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 97
# --- translated method: test97 ---
strBuilder0 = StrBuilder()
collection0 = None
string0 = "}:`W\\aT\"A$O8"
strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8")
strBuilder1 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher()
strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "")
linkedList0 = None
linkedList0 = LinkedList((Collection<?>) None)
} catch(Throwable t) {
verifyOracleException(t)

# Test 15
# --- translated method: test15 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2993
# --- translated method: test2993 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4804
# --- translated method: test4804 ---
strBuilder0 = StrBuilder(3374)
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charBuffer0 = CharBuffer.allocate(340)
writer0 = strBuilder_StrBuilderWriter0.append(JObject(charBuffer0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("")
int1 = strBuilder0.indexOf("java.class.version", 57)
strBuilder1 = StrBuilder(1185)
strBuilder2 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 33
strBuilder2.insert(33, JDouble(0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4593
# --- translated method: test4593 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
string0 = "*it5jM\\uhk!D "
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject(string0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("?s W")
strBuilder2 = strBuilder0.deleteAll(string0)
strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_")
strMatcher_CharMatcher0 = CharMatcher('l')
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 953
strBuilder4.charAt(953)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3786
# --- translated method: test3786 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
int0 = strBuilder1.indexOf("&", 2)
strBuilder2 = StrBuilder(445)
strBuilder3 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4
strBuilder3.insert(4, JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3752
# --- translated method: test3752 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('%')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
int0 = strBuilder3.indexOf(JObject(None, JClass("java.lang.String")), (-1648))
strBuilder4 = StrBuilder(445)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1799
# --- translated method: test1799 ---
strBuilder0 = StrBuilder()
stringBuffer0 = StringBuffer("`")
strBuilder1 = StrBuilder("end < start")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll_original("end < start")
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1149
# --- translated method: test1149 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9")
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf("M+%S9")
strBuilder2 = strBuilder1.deleteCharAt(0)
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE)
} catch(Throwable t) {
verifyOracleException(t)

# Test 699
# --- translated method: test699 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", JObject(None, JClass("java.lang.String")))
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 290
# --- translated method: test290 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('0')
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[7]
charArray0[0] = '0'
charArray0[1] = '0'
charArray0[2] = '0'
charArray0[3] = '0'
char0 = 'I'
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder_StrBuilderWriter0.append(JObject(stringBuffer0, JClass("CharSequence")))
charArray0[4] = 'I'
charArray0[5] = '0'
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
string0 = "os.name"
int0 = strBuilder1.indexOf("os.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 97
# --- translated method: test97 ---
strBuilder0 = StrBuilder()
collection0 = None
string0 = "}:`W\\aT\"A$O8"
strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8")
strBuilder1 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher()
strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "")
linkedList0 = None
linkedList0 = LinkedList((Collection<?>) None)

# Test 2993
# --- translated method: test2993 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1475
# --- translated method: test1475 ---
string0 = "j4GLW5Pzdpld/+{x]:3"
strBuilder0 = StrBuilder("j4GLW5Pzdpld/+{x]:3")
string1 = "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter"
strBuilder1 = strBuilder0.replaceAll("j4GLW5Pzdpld/+{x]:3", "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
strBuilder2 = strBuilder1.setLength(1)
strTokenizer0 = strBuilder1.asTokenizer()
int0 = 1593
int1 = (-1857)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder1.append("j4GLW5Pzdpld/+{x]:3", (-1857), 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1462
# --- translated method: test1462 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append(0.0)
int0 = strBuilder1.lastIndexOf("F5{rq2U)", 4217)
strBuilder2 = strBuilder0.append(JObject(strBuilder1, JClass("java.lang.Object")))
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder3 = strBuilder1.setLength(4217)
stringBuffer0 = strBuilder3.toStringBuffer()
strBuilder4 = strBuilder2.deleteAll("StrTokenizer[not tokenized yet]")
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject(strBuilder4, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder5 = strBuilder1.appendWithSeparators(objectArray0, "StrTokenizer[not tokenized yet]")
string1 = strBuilder2.substring(495)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder1.deleteAll(string1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1006
# --- translated method: test1006 ---
strBuilder0 = StrBuilder(32)
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
strBuilder4 = strBuilder2.replaceAll("$Il@rjgp<", "$Il@rjgp<")
string0 = strBuilder3.midString(1072, 1072)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)
} catch(Throwable t) {
verifyOracleException(t)

# Test 966
# --- translated method: test966 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.replaceAll("^aY~2q`d", "^aY~2q`d")
objectArray0 = JArray(JClass("java.lang.Object"))(3)
objectArray0[0] = JObject(strBuilder0, JClass("java.lang.Object"))
strBuilder2 = strBuilder1.setLength(1)
strTokenizer0 = strBuilder1.asTokenizer()
string0 = strTokenizer0.previousToken()
strBuilder3 = StrBuilder()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("^aY~2q`d")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1
strBuilder2.setCharAt(1, 'R')
} catch(Throwable t) {
verifyOracleException(t)

# Test 448
# --- translated method: test448 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder0.append("", 1593, (-1857))
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
reader0 = strBuilder0.asReader()
strBuilder1 = strBuilder0.insert(0, JFloat(0))
strBuilder2 = strBuilder1.deleteAll_original("PJ}43<fB+*o[-")
strBuilder3 = strBuilder0.append(644.7)
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder4 = strBuilder3.insert(0, JFloat(0.0))
string0 = strBuilder4.substring(0, 0)
strBuilder5 = strBuilder2.insert(0, JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# length must be valid
strBuilder2.append(strBuilder1, 0, (-741))
} catch(Throwable t) {
verifyOracleException(t)

# Test 50
# --- translated method: test50 ---
strBuilder0 = StrBuilder(0)
strBuilder1 = strBuilder0.appendNull()
strBuilder2 = strBuilder1.append(JDouble(0))
strBuilder3 = strBuilder1.append(0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1451
strBuilder3.insert(1451, JObject(strBuilder2, JClass("java.lang.Object")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 34
# --- translated method: test34 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
charArray0 = new char[6]
charArray0[0] = 'O'
charArray0[1] = 'Q'
charArray0[2] = 'r'
charArray0[3] = 'T'
charArray0[4] = '1'
charArray0[5] = '7'
strBuilder1 = strBuilder0.append(charArray0)
strBuilder2 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 108
strBuilder0.setCharAt(108, '7')
} catch(Throwable t) {
verifyOracleException(t)

# Test 32
# --- translated method: test32 ---
strBuilder0 = StrBuilder()
string0 = "user.language"
strBuilder1 = strBuilder0.deleteAll("user.language")
int0 = 3
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 3
strBuilder1.insert(3, '^')
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder("]rng85W")
int0 = 114
charArray0 = new char[5]
charArray0[0] = '7'
charArray0[1] = 'd'
charArray0[2] = 'k'
charArray0[3] = '-'
char0 = 'r'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 545
strBuilder0.insert(545, JLong(114))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1462
# --- translated method: test1462 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append(0.0)
int0 = strBuilder1.lastIndexOf("F5{rq2U)", 4217)
strBuilder2 = strBuilder0.append(JObject(strBuilder1, JClass("java.lang.Object")))
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder3 = strBuilder1.setLength(4217)
stringBuffer0 = strBuilder3.toStringBuffer()
strBuilder4 = strBuilder2.deleteAll("StrTokenizer[not tokenized yet]")
objectArray0 = JArray(JClass("java.lang.Object"))(2)
objectArray0[0] = JObject(strBuilder4, JClass("java.lang.Object"))
objectArray0[1] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder5 = strBuilder1.appendWithSeparators(objectArray0, "StrTokenizer[not tokenized yet]")
string1 = strBuilder2.substring(495)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder1.deleteAll(string1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1006
# --- translated method: test1006 ---
strBuilder0 = StrBuilder(32)
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
strBuilder4 = strBuilder2.replaceAll("$Il@rjgp<", "$Il@rjgp<")
string0 = strBuilder3.midString(1072, 1072)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)

# Test 5212
# --- translated method: test5212 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strBuilder1 = strBuilder0.appendFixedWidthPadLeft(29, 29, 'h')
strBuilder2 = strBuilder1.clear()
strBuilder3 = strBuilder2.append("_MM|L,O_", 0, 0)
strBuilder4 = strBuilder1.append(2)
strBuilder5 = StrBuilder('2')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.deleteAll("4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3141
# --- translated method: test3141 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strBuilder1 = strBuilder0.appendFixedWidthPadLeft(29, 29, 'h')
strBuilder2 = strBuilder0.deleteAll('2')
strBuilder3 = strBuilder1.clear()
strBuilder4 = strBuilder3.append("_MM|L,O_", 0, 0)
strBuilder5 = strBuilder1.append(2)
strBuilder6 = StrBuilder(", Length: 0")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.deleteAll("4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8449
# --- translated method: test8449 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder1 = strBuilder0.replaceAll("java.io.tmpdir", "[Defects4J_BugReport_Violation]")
charArray0 = new char[13]
charArray0[0] = 'q'
charArray0[2] = 'U'
strBuilder2 = strBuilder0.append(charArray0)
strBuilder2.buffer = charArray0
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.deleteAll('U')
} catch(Throwable t) {
verifyOracleException(t)

# Test 9095
# --- translated method: test9095 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
int0 = strBuilder0.lastIndexOf(strMatcher0)
strBuilder_StrBuilderReader0.reset()
strBuilder0.size = 361
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10561
# --- translated method: test10561 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder1 = strBuilder0.deleteFirst("t&{")
strBuilder2 = strBuilder1.append(JFloat(1.0))
string0 = strBuilder1.midString((-1783), 43)
strBuilder0.size = 361
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8026
# --- translated method: test8026 ---
int0 = 91
strBuilder0 = StrBuilder(91)
strBuilder1 = strBuilder0.deleteFirst("WGEo-Cu/2%qE.6(cHJ}")
strBuilder2 = strBuilder1.append(JLong(1903))
strBuilder3 = strBuilder0.deleteAll('3')
strBuilder4 = strBuilder3.ensureCapacity(91)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 91
strBuilder3.insert(91, JDouble(91))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2107
# --- translated method: test2107 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder0.size = 361
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 6677
# --- translated method: test6677 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("Ey")
strBuilder2 = strBuilder1.setNewLineText("awt.toolkit")
strBuilder3 = strBuilder0.deleteFirst("Ey")
strMatcher0 = StrMatcher.charMatcher('k')
strMatcher1 = StrMatcher.charMatcher('k')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("Ey")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3558
# --- translated method: test3558 ---
strBuilder0 = StrBuilder()
char0 = '*'
strBuilder1 = strBuilder0.append(JLong(14))
strBuilder2 = strBuilder1.ensureCapacity((-2627))
string0 = "*gmqa~`"
strBuilder3 = strBuilder2.append("*gmqa~`")
int0 = 1000
strBuilder0.size = 1000
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.deleteAll('*')
} catch(Throwable t) {
verifyOracleException(t)

# Test 9925
# --- translated method: test9925 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
int0 = strBuilder0.indexOf("")
strBuilder2 = strBuilder0.ensureCapacity(108)
strBuilder3 = strBuilder1.append(False)
strBuilder4 = strBuilder2.append("'\"")
strMatcher_TrimMatcher0 = TrimMatcher()
strBuilder5 = strBuilder1.deleteFirst("'\"")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.deleteAll("'\"")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10172
# --- translated method: test10172 ---
strBuilder0 = StrBuilder("end < start")
strMatcher0 = StrMatcher.trimMatcher()
int0 = strBuilder0.lastIndexOf(strMatcher0)
strMatcher1 = StrMatcher.stringMatcher(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.replaceFirst(strMatcher0, "end < start")
strBuilder0.size = 845
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("end < start")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10971
# --- translated method: test10971 ---
strBuilder0 = StrBuilder("end < start")
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder0.size = 845
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("end < start")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10736
# --- translated method: test10736 ---
strBuilder0 = StrBuilder("end < start")
strBuilder0.size = 845
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("end < start")
} catch(Throwable t) {
verifyOracleException(t)

# Test 7956
# --- translated method: test7956 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strBuilder0.size = 361
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1209
# --- translated method: test1209 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder0.size = 361
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder0.deleteAll("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1985
# --- translated method: test1985 ---
strBuilder0 = new StrBuilder("(,*=2gafNLYfb#N")
strMatcher_TrimMatcher0 = TrimMatcher()
strBuilder1 = strBuilder0.replaceAll_original("(,*=2gafNLYfb#N", "(,*=2gafNLYfb#N")
strMatcher0 = StrMatcher.charSetMatcher("4I")
strBuilder1.size = 3188
strBuilder2 = strBuilder1.setLength(3188)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.deleteAll("(,*=2gafNLYfb#N")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2326
# --- translated method: test2326 ---
strBuilder0 = StrBuilder((-90))
linkedList0 = LinkedList()
linkedList0.addLast(strBuilder0)
strBuilder1 = strBuilder0.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "mO12,e]+l:a(-xh?")
strBuilder2 = strBuilder1.replaceAll("1.3", "u.p.H")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer1.reset()
strBuilder3 = strBuilder1.replaceAll("3RAaL9qL4S", "1.3")
charArray0 = new char[4]
charArray0[0] = ';'
charArray0[1] = ';'
charArray0[2] = '{'
charArray0[3] = 'S'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 576
strBuilder0.insert(576, charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2080
# --- translated method: test2080 ---
strBuilder0 = StrBuilder("[Defects4J_BugReport_Violation]")
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
string0 = ""
strBuilder2 = strBuilder0.append("")
int0 = 747
strBuilder3 = StrBuilder(410)
strBuilder4 = StrBuilder("")
int1 = 512
strBuilder5 = strBuilder1.deleteFirst("")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.trim()
strBuilder8 = StrBuilder("@,4~")
int2 = 110
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.toCharArray(747, 110)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1838
# --- translated method: test1838 ---
string0 = "[Defects4J_BugReport_Violation]"
strBuilder0 = StrBuilder("[Defects4J_BugReport_Violation]")
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder2 = strBuilder0.append("")
int0 = 747
strBuilder3 = StrBuilder(410)
strBuilder4 = StrBuilder("")
int1 = 512
charArray0 = None
strBuilder5 = strBuilder1.deleteFirst("")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.trim()
strBuilder8 = StrBuilder("@,4~")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.toCharArray(747, 110)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1064
# --- translated method: test1064 ---
strBuilder0 = StrBuilder()
strBuilder0.size = (-1735)
strBuilder1 = strBuilder0.replaceFirst("`/Ci8]>/)D1a\"bw331", "`/Ci8]>/)D1a\"bw331")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
boolean0 = strBuilder1.contains(strMatcher0)
boolean1 = strBuilder0.contains(JObject(None, JClass("java.lang.String")))
charArray0 = new char[4]
charArray0[0] = '9'
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
boolean2 = strBuilder_StrBuilderReader0.markSupported()
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder2.replaceAll("0", "")
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.append(charArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1265
# --- translated method: test1265 ---
strBuilder0 = StrBuilder(0)
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.replaceAll("", "")
strBuilder2 = strBuilder1.deleteAll("user.name")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset()
string0 = strBuilder0.midString(114, 5)
strBuilder3 = strBuilder1.append(strBuilder0)
strBuilder4 = strBuilder1.deleteAll('8')
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
int0 = strBuilder4.indexOf("\"uD[cIM`:*u", 2)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 114
strBuilder0.insert(114, "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1960
# --- translated method: test1960 ---
strBuilder0 = StrBuilder((-90))
linkedList0 = LinkedList()
linkedList0.addLast(strBuilder0)
strBuilder1 = strBuilder0.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "mO12,e]+l:a(-xh?")
strBuilder2 = strBuilder1.replaceAll("1.3", "u.p.H")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer1.reset()
strMatcher0 = StrMatcher.charSetMatcher((char[]) None)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -90
strBuilder1.insert((-90), JFloat((-90)))
} catch(Throwable t) {
verifyOracleException(t)

# Test 356
# --- translated method: test356 ---
strBuilder0 = StrBuilder("[Q")
strBuilder1 = strBuilder0.deleteFirst(',')
int0 = strBuilder1.indexOf("[Q", 0)
strBuilder2 = strBuilder1.insert(0, "[Q")
strMatcher0 = StrMatcher.charMatcher(',')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 44
strBuilder2.insert(44, (char[]) None, 3216, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1217
# --- translated method: test1217 ---
string0 = "[Defects4J_BugReport_Violation]"
strBuilder0 = StrBuilder("[Defects4J_BugReport_Violation]")
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strBuilder_StrBuilderWriter0.close()
strBuilder2 = strBuilder0.append("")
strBuilder3 = StrBuilder(410)
strBuilder4 = StrBuilder("")
int0 = 512
charArray0 = None
strBuilder5 = strBuilder1.deleteFirst("")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.trim()
strBuilder8 = StrBuilder("@,4~")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.toCharArray(747, 110)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2145
# --- translated method: test2145 ---
strBuilder0 = StrBuilder(0)
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.replaceAll("", "")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder0.midString(114, 5)
strBuilder2 = strBuilder1.append(strBuilder0)
strBuilder3 = strBuilder1.deleteAll('8')
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
int0 = strBuilder3.indexOf("\"uD[cIM`:*u", 2)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 114
strBuilder0.insert(114, "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2543
# --- translated method: test2543 ---
strBuilder0 = StrBuilder("")
strBuilder1 = StrBuilder("/[b-2")
strBuilder2 = strBuilder1.deleteAll_original("/[b-2")
strTokenizer0 = StrTokenizer.getCSVInstance("/[b-2")
strBuilder3 = strBuilder1.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "")
strBuilder4 = strBuilder0.minimizeCapacity()
char0 = 'N'
stringBuffer0 = None
stringBuffer0 = StringBuffer((-628))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1995
# --- translated method: test1995 ---
strBuilder0 = StrBuilder((-2985))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.close()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write((-869))
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0.close()
strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc")
strBuilder3 = strBuilder2.appendFixedWidthPadRight(JObject("a2#U YF'@2Xhc", JClass("java.lang.Object")), (-2985), 'O')
charArray0 = new char[4]
charArray0[0] = 'O'
charArray0[1] = 'O'
charArray0[2] = 'O'
strBuilder4 = strBuilder0.append(charArray0, 0, 0)
strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = strBuilder2.trim()
string0 = "ZaOo_#a+|9~Pb"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder5.append("ZaOo_#a+|9~Pb", (-2349), 97)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2365
# --- translated method: test2365 ---
strBuilder0 = StrBuilder("[Q")
strBuilder1 = strBuilder0.deleteFirst(',')
int0 = strBuilder1.indexOf("[Q", 0)
strBuilder2 = strBuilder1.insert(0, "[Q")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 44
strBuilder2.insert(44, (char[]) None, 3216, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2437
# --- translated method: test2437 ---
string0 = "[Q"
strBuilder0 = StrBuilder("[Q")
strBuilder1 = strBuilder0.deleteFirst(',')
int0 = strBuilder1.indexOf("[Q", 0)
strBuilder2 = strBuilder1.insert(0, "[Q")
strMatcher0 = StrMatcher.charMatcher(',')
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 44
strBuilder2.insert(44, (char[]) None, 3216, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2590
# --- translated method: test2590 ---
strBuilder0 = StrBuilder("length must be valid")
linkedList0 = LinkedList()
linkedList0.addLast(strBuilder0)
strBuilder1 = strBuilder0.replaceAll("1.3", "")
strBuilder2 = strBuilder1.deleteFirst("@;b(KoOL2@)HEyd'M^K")
char0 = 'P'
int0 = (-653)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -653
strBuilder2.insert((-653), 'P')
} catch(Throwable t) {
verifyOracleException(t)

# Test 1974
# --- translated method: test1974 ---
strBuilder0 = StrBuilder("length must be valid")
strBuilder1 = strBuilder0.replaceAll("length must be valid", JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset()
strBuilder3 = strBuilder1.append(JObject(None, JClass("java.lang.String")))
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.appendFixedWidthPadLeft(3, 3, 'U')
string0 = strBuilder0.getNullText()
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
charArray0 = new char[5]
charArray0[0] = 'U'
charArray0[1] = '*'
charArray0[2] = 'h'
charArray0[3] = 'g'
charArray0[4] = 'q'
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderReader0.read(charArray0, 3, (-1220))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1777
# --- translated method: test1777 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.deleteFirst('v')
int0 = strBuilder0.indexOf("", 31)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 100
strBuilder1.insert(100, "!w;#<Msf")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1473
# --- translated method: test1473 ---
strBuilder0 = StrBuilder(117)
linkedList0 = LinkedList()
linkedList0.addLast(strBuilder0)
strBuilder1 = strBuilder0.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "B")
strBuilder2 = strBuilder0.replaceAll("SAA?bPnZPZI~I?g:", "1.3")
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset()
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder0.insert(117, JFloat(117))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1154
# --- translated method: test1154 ---
strBuilder0 = StrBuilder((-2985))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.close()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.deleteFirst('\'')
string0 = "Qf7t4mmfA-gqbx!,"
int0 = strBuilder1.indexOf("Qf7t4mmfA-gqbx!,", (-1464))
strBuilder2 = StrBuilder(117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2985
strBuilder2.insert((-2985), "Qf7t4mmfA-gqbx!,")
} catch(Throwable t) {
verifyOracleException(t)

# Test 797
# --- translated method: test797 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.replaceAll("lFk_bc^A2G.dH%y?", "|,/|Ih/*USp%fbA2<")
strBuilder2 = strBuilder0.deleteAll("")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset()
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -4701
strBuilder0.insert((-4701), JFloat((-4701)))
} catch(Throwable t) {
verifyOracleException(t)

# Test 773
# --- translated method: test773 ---
strBuilder0 = StrBuilder(1467)
char0 = 'A'
strBuilder1 = strBuilder0.appendFixedWidthPadRight(1467, 1467, 'A')
string0 = ">OO(C1?ksu"
strBuilder2 = strBuilder1.deleteAll(">OO(C1?ksu")
strBuilder3 = strBuilder0.append(JLong(1467))
strBuilder4 = strBuilder0.minimizeCapacity()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1734
strBuilder4.insert((-1734), JDouble((-1734)))
} catch(Throwable t) {
verifyOracleException(t)

# Test 771
# --- translated method: test771 ---
strBuilder0 = StrBuilder((-2985))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.close()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write((-869))
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0.close()
strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc")
strBuilder3 = strBuilder2.appendFixedWidthPadRight(JObject("a2#U YF'@2Xhc", JClass("java.lang.Object")), (-2985), 'O')
charArray0 = new char[4]
charArray0[0] = 'O'
charArray0[1] = 'O'
charArray0[2] = 'O'
charArray0[3] = 'O'
strBuilder4 = strBuilder0.append(charArray0, 0, 0)
strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = strBuilder2.trim()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# length must be valid
strBuilder5.append("ZaOo_#a+|9~Pb", 5, 97)
} catch(Throwable t) {
verifyOracleException(t)

# Test 522
# --- translated method: test522 ---
strBuilder0 = StrBuilder((-2985))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.close()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0.close()
strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc")
strBuilder3 = strBuilder2.appendFixedWidthPadRight(JObject("a2#U YF'@2Xhc", JClass("java.lang.Object")), (-2985), 'O')
charArray0 = new char[4]
charArray0[0] = 'O'
charArray0[1] = 'O'
charArray0[2] = 'O'
charArray0[3] = 'O'
strBuilder4 = strBuilder0.append(charArray0, 0, 0)
strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = strBuilder2.trim()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# length must be valid
strBuilder5.append("ZaOo_#a+|9~Pb", 5, 97)
} catch(Throwable t) {
verifyOracleException(t)

# Test 228
# --- translated method: test228 ---
strBuilder0 = StrBuilder("hb*~")
strBuilder1 = strBuilder0.deleteFirst(',')
int0 = strBuilder1.indexOf("hb*~", 0)
strBuilder2 = strBuilder1.insert(0, "hb*~")
strMatcher0 = StrMatcher.charMatcher(',')
strBuilder3 = strBuilder2.replace(strMatcher0, ";^%%l>y8~NF|;", 0, 0, (-392))
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
charArray0 = new char[5]
charArray0[0] = ','
charArray0[1] = 'b'
strBuilder4 = strBuilder1.deleteAll('b')
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
charArray0[2] = ','
charArray0[3] = ','
charArray0[4] = ','
int1 = strBuilder_StrBuilderReader0.read(charArray0, 0, 0)
boolean0 = strBuilder_StrBuilderReader0.markSupported()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2385
strBuilder0.insert(2385, 66)
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
string0 = "length must be valid"
strBuilder0 = StrBuilder("length must be valid")
strBuilder1 = strBuilder0.deleteAll_original("length must be valid")
int0 = 0
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 0
strBuilder0.setCharAt(0, '4')
} catch(Throwable t) {
verifyOracleException(t)

# Test 48
# --- translated method: test48 ---
int0 = 1915
strBuilder0 = StrBuilder(1915)
strBuilder1 = strBuilder0.deleteAll("t~\"")
char0 = '.'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1915
strBuilder0.setCharAt(1915, '.')
} catch(Throwable t) {
verifyOracleException(t)

# Test 42
# --- translated method: test42 ---
strBuilder0 = StrBuilder()
strBuilder0.size = (-1735)
strBuilder1 = strBuilder0.replaceFirst("`/Ci8]>/)D1a\"bw331", "`/Ci8]>/)D1a\"bw331")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
boolean0 = strBuilder1.contains(strMatcher0)
boolean1 = strBuilder0.contains(JObject(None, JClass("java.lang.String")))
charArray0 = new char[4]
charArray0[0] = '9'
charArray0[1] = '-'
charArray0[2] = '>'
charArray0[3] = 'c'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1735
strBuilder1.insert((-1735), charArray0, 0, (-2175))
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30 ---
strBuilder0 = StrBuilder((-2985))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder_StrBuilderReader0.reset()
strBuilder_StrBuilderReader0.close()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder_StrBuilderWriter0.close()
strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc")
strBuilder3 = strBuilder2.appendFixedWidthPadRight(JObject("a2#U YF'@2Xhc", JClass("java.lang.Object")), (-2985), 'O')
charArray0 = new char[4]
charArray0[0] = 'O'
charArray0[1] = 'O'
charArray0[2] = 'O'
charArray0[3] = 'O'
strBuilder4 = strBuilder0.append(charArray0, 0, 0)
strBuilder5 = strBuilder2.deleteFirst("[Defects4J_BugReport_Violation]")
boolean0 = strBuilder0.isEmpty()
strBuilder6 = strBuilder2.trim()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# length must be valid
strBuilder5.append("ZaOo_#a+|9~Pb", 0, 97)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2513
# --- translated method: test2513 ---
strBuilder0 = StrBuilder(117)
linkedList0 = LinkedList()
linkedList0.addLast(strBuilder0)
strBuilder1 = strBuilder0.replaceAll("SAA?bPnZPZI~I?g:", "1.3")
strBuilder2 = strBuilder0.deleteFirst("1.3")
char0 = 'P'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 117
strBuilder0.insert(117, 'P')
} catch(Throwable t) {
verifyOracleException(t)

# Test 26
# --- translated method: test26 ---
strBuilder0 = StrBuilder("Z")
strBuilder1 = strBuilder0.deleteFirst(',')
int0 = strBuilder1.indexOf("Z", 0)
strBuilder2 = strBuilder1.insert(0, "Z")
strMatcher0 = StrMatcher.charMatcher(',')
strBuilder3 = strBuilder2.replace(strMatcher0, ";^%%l>y8~NF|;", 0, 0, (-392))
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder1.StrBuilderReader()
charArray0 = new char[5]
charArray0[0] = ','
charArray0[1] = 'b'
strBuilder4 = strBuilder1.deleteAll('b')
strTokenizer1 = strBuilder1.asTokenizer()
charArray0[2] = ','
charArray0[3] = ','
charArray0[4] = ','
int1 = strBuilder_StrBuilderReader0.read(charArray0, 0, 0)
boolean0 = strBuilder_StrBuilderReader0.markSupported()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 2385
strBuilder0.insert(2385, 66)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
string0 = ""
strBuilder0 = StrBuilder("")
stringBuffer0 = StringBuffer()
int0 = 0
strMatcher0 = StrMatcher.charSetMatcher("Q(sR0")
int1 = strBuilder0.indexOf(strMatcher0, 1076)
stringBuffer1 = stringBuffer0.insert(0, '6')
int2 = (-306)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -306
stringBuffer1.insert((-306), (char[]) None)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
int0 = 1484
strBuilder0 = StrBuilder(1484)
string0 = "[Defects4J_BugReport_Violation]"
strBuilder1 = strBuilder0.append("[Defects4J_BugReport_Violation]")
int1 = 1459
char0 = '7'
strBuilder2 = strBuilder0.appendFixedWidthPadLeft(1484, 1459, '7')
int2 = (-166)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -166
strBuilder2.insert((-166), (-166))
} catch(Throwable t) {
verifyOracleException(t)

# Test 797
# --- translated method: test797 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.replaceAll("lFk_bc^A2G.dH%y?", "|,/|Ih/*USp%fbA2<")
strBuilder2 = strBuilder0.deleteAll("")
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset()
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -4701
strBuilder0.insert((-4701), JFloat((-4701)))
} catch(Throwable t) {
verifyOracleException(t)
