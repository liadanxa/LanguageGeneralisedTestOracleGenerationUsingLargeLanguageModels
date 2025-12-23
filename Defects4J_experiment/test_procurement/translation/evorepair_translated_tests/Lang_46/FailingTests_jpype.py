# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_46\FailingTests.java

from java.io import File
from java.io import StringWriter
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
from org.apache.commons.lang import StringEscapeUtils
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

# Test 17469
# --- translated method: test17469 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.escapeJava_original("/")
string3 = StringEscapeUtils.unescapeHtml("/")
string4 = StringEscapeUtils.escapeJava("\\/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 17382
# --- translated method: test17382 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("")
string4 = "\\u0"
string5 = StringEscapeUtils.escapeJava(string4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 16966
# --- translated method: test16966 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.escapeJava_original("/")
string3 = StringEscapeUtils.escapeHtml("")
string4 = StringEscapeUtils.escapeJava("\\/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 15368
# --- translated method: test15368 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava_original("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 14949
# --- translated method: test14949 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.escapeCsv("/")
string3 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 17274
# --- translated method: test17274 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/eP")

# Test 16644
# --- translated method: test16644 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(" /U.")

# Test 17184
# --- translated method: test17184 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("N")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 15029
# --- translated method: test15029 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.unescapeJava("/")
string3 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 16458
# --- translated method: test16458 ---
string0 = StringEscapeUtils.escapeHtml("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 17065
# --- translated method: test17065 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(")Y$)[/=4BkU3OZpSm")

# Test 17486
# --- translated method: test17486 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 16718
# --- translated method: test16718 ---
string0 = StringEscapeUtils.unescapeJava("/")
string1 = StringEscapeUtils.escapeJava_original("/")
string2 = StringEscapeUtils.escapeHtml("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 2864
# --- translated method: test2864 ---
string0 = StringEscapeUtils.escapeHtml(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJavaScript("I")
string2 = StringEscapeUtils.escapeJava_original("")
string3 = StringEscapeUtils.unescapeXml("dk/DiU_im yT")
string4 = StringEscapeUtils.escapeHtml("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("yPO0d/0$ANnQ")

# Test 2167
# --- translated method: test2167 ---
string0 = StringEscapeUtils.escapeJavaScript("AN*`?j*:xZ7KyM")
string1 = StringEscapeUtils.unescapeJava("AN*`?j*:xZ7KyM")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 1384
# --- translated method: test1384 ---
string0 = StringEscapeUtils.unescapeCsv(">j%U=>:j@2Ckt")
string1 = StringEscapeUtils.unescapeJavaScript(">j%U=>:j@2Ckt")
string2 = StringEscapeUtils.escapeJava_original(">j%U=>:j@2Ckt")
string3 = "\\u000"
string4 = StringEscapeUtils.unescapeXml(string3)
string5 = StringEscapeUtils.escapeHtml(">j%U=>:j@2Ckt")
string6 = StringEscapeUtils.unescapeCsv("")
string7 = StringEscapeUtils.escapeJava_original(">j%U=>:j@2Ckt")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("dk/Di_im yT", JClass("CharSequence")))
stringWriter0.close()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.io.Writer")), "/)-P${_")
} catch(Throwable t) {
verifyOracleException(t)

# Test 78
# --- translated method: test78 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava_original("/")
stringWriter0 = StringWriter(32)
char0 = 'u'
charArray0 = new char[8]
charArray0[0] = 'u'
charArray0[1] = 'u'
charArray0[2] = 'u'
charArray0[3] = 'u'
charArray0[4] = 'u'
charArray0[5] = 'u'
charArray0[6] = 'u'
charArray0[7] = 'u'
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
stringWriter0.write(charArray0, 32, 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 52
# --- translated method: test52 ---
string0 = "''"
string1 = StringEscapeUtils.unescapeJavaScript("''")
string2 = StringEscapeUtils.escapeJavaScript("''")
string3 = StringEscapeUtils.escapeXml("''")
stringWriter0 = StringWriter()
charArray0 = new char[0]
stringWriter0.write(charArray0)
stringWriter0.close()
stringWriter1 = stringWriter0.append('<')
string4 = ""
stringWriter1.flush()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "")
stringWriter0.write(charArray0)
string5 = StringEscapeUtils.unescapeCsv("''")
stringWriter2 = stringWriter1.append(JObject("", JClass("CharSequence")))
stringWriter0.write(charArray0, 0, 0)
stringWriter3 = stringWriter1.append(JObject("''", JClass("CharSequence")), 0, 0)
stringWriter1.write(0)
stringWriter4 = stringWriter1.append('<')
string6 = StringEscapeUtils.escapeJavaScript("trade")
string7 = StringEscapeUtils.unescapeJava("5)]AKLZ")
StringEscapeUtils.escapeJavaScript(JObject(stringWriter1, JClass("java.io.Writer")), "5)]AKLZ")
string8 = StringEscapeUtils.escapeSql("''")
string9 = StringEscapeUtils.escapeJava_original("''''")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4095
stringWriter0.write("''''", 4095, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2348
# --- translated method: test2348 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("P0UtOv_/=U1")

# Test 40
# --- translated method: test40 ---
string0 = StringEscapeUtils.unescapeJava("")
stringWriter0 = StringWriter(0)
stringWriter0.close()
stringWriter0.flush()
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "")
string1 = "8482"
stringWriter0.write("", 0, 0)
StringEscapeUtils.escapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "8482")
string2 = StringEscapeUtils.unescapeJavaScript("8482")
int0 = 148
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 148
stringWriter0.append(JObject("8482", JClass("CharSequence")), 0, 148)
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38 ---
stringWriter0 = StringWriter()
string0 = "\\u"
stringWriter1 = stringWriter0.append('/')
string1 = StringEscapeUtils.escapeJava_original(string0)
# Undeclared exception: java.lang.IndexOutOfBoundsException
# no message in exception (getMessage() returned null)
CharBuffer.wrap(JObject("\\u", JClass("CharSequence")), 81, 81)
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20 ---
string0 = "aelig"
string1 = StringEscapeUtils.escapeJava("aelig")
string2 = StringEscapeUtils.unescapeHtml("aelig")
stringWriter0 = StringWriter(0)
stringWriter1 = stringWriter0.append(JObject("aelig", JClass("CharSequence")))
stringWriter2 = stringWriter0.append('5')
charArray0 = new char[4]
charArray0[0] = '5'
charArray0[1] = '5'
charArray0[2] = '5'
charArray0[3] = '5'
stringWriter0.write(charArray0, 0, 0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1060
stringWriter0.append(JObject("aelig", JClass("CharSequence")), (-1060), 3004)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2348
# --- translated method: test2348 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("P0UtOv_/=U1")

# Test 17786
# --- translated method: test17786 ---
string0 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 21368
# --- translated method: test21368 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/&7x$zY 'U")

# Test 21364
# --- translated method: test21364 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("JR2] gCP!/Ci*o\u0000")

# Test 21490
# --- translated method: test21490 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 21755
# --- translated method: test21755 ---
string0 = StringEscapeUtils.escapeJavaScript("JR2] gP!/i*o\u0000")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("JR2] gP!/i*o\\0")

# Test 21758
# --- translated method: test21758 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("YS;!Y/w")

# Test 2750
# --- translated method: test2750 ---
string0 = StringEscapeUtils.escapeJavaScript("{x3}W/,.s")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("{x3}W/,.s")

# Test 2030
# --- translated method: test2030 ---
string0 = StringEscapeUtils.escapeJavaScript("xlEzF(/Z")
charBuffer0 = CharBuffer.wrap(JObject("xlEzF(/Z"), JClass("CharSequence"))
string1 = StringEscapeUtils.escapeXml("xlEzF(/Z")
string2 = StringEscapeUtils.escapeJava("x!b*iHl")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("x!b*iHl", JClass("CharSequence")))
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "defects4j.instrumentation.enabled")
stringEscapeUtils0 = StringEscapeUtils()
string3 = StringEscapeUtils.unescapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 408
# --- translated method: test408 ---
string0 = StringEscapeUtils.unescapeXml("{x3}W/,.s")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("{x3}W/,.s")

# Test 15505
# --- translated method: test15505 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D")
string2 = StringEscapeUtils.escapeJavaScript("org.apache.commons.lang.StringEscapeUtils")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 15473
# --- translated method: test15473 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 12492
# --- translated method: test12492 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("!0/l;}l;,~_>ETf^N")

# Test 14941
# --- translated method: test14941 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("o4}/ b+'x%*ghvig,n")

# Test 14285
# --- translated method: test14285 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("E3m%oV<F/!5g3")

# Test 12371
# --- translated method: test12371 ---
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("Ox]wZ yq8p8/R*")

# Test 15173
# --- translated method: test15173 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("| J21S%Q=9QL=/d*J6")

# Test 15586
# --- translated method: test15586 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("~H/-xz")

# Test 14835
# --- translated method: test14835 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
stringWriter0 = StringWriter(102)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("~H/-xz")

# Test 14179
# --- translated method: test14179 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
string2 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 15127
# --- translated method: test15127 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 15487
# --- translated method: test15487 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("Ox]wZ yq8p8/R*")

# Test 15117
# --- translated method: test15117 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(";MRA>/.pR9_)PT]F.")

# Test 14636
# --- translated method: test14636 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("!0/l;}l;,~_>ETf^N")

# Test 3713
# --- translated method: test3713 ---
string0 = StringEscapeUtils.unescapeXml("Igrave")
string1 = StringEscapeUtils.escapeJava_original("/DR")
string2 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT")
string3 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT")
string4 = StringEscapeUtils.escapeXml("Igrave")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/DR")

# Test 1533
# --- translated method: test1533 ---
string0 = StringEscapeUtils.escapeJava("D_]n?p]?!O 1pw+{.")
stringWriter0 = StringWriter()
string1 = "pa}1,"
writer0 = None
string2 = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJava(JObject(None, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))

# Test 1509
# --- translated method: test1509 ---
string0 = StringEscapeUtils.unescapeJavaScript("7/B")
string1 = StringEscapeUtils.escapeSql("The Writer must not be None")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("7/B")

# Test 4913
# --- translated method: test4913 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/DR")

# Test 18438
# --- translated method: test18438 ---
string0 = StringEscapeUtils.unescapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 17804
# --- translated method: test17804 ---
string0 = StringEscapeUtils.unescapeXml("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 17307
# --- translated method: test17307 ---
string0 = StringEscapeUtils.escapeCsv("/")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 16514
# --- translated method: test16514 ---
string0 = StringEscapeUtils.unescapeXml("")
string1 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 18971
# --- translated method: test18971 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJavaScript("")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter0.append(JObject("", JClass("CharSequence")))
stringWriter2.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("&a\\3/<x*;?3")

# Test 15111
# --- translated method: test15111 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter1.append(JObject("", JClass("CharSequence")))
stringWriter1.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h")

# Test 14739
# --- translated method: test14739 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("/", JClass("CharSequence")))
stringWriter2 = stringWriter1.append(JObject("/", JClass("CharSequence")))
stringWriter1.close()
stringWriter2.close()
stringWriter2.write("/")
string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J")
string1 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 6821
# --- translated method: test6821 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter()
stringWriter2 = stringWriter1.append(JObject("", JClass("CharSequence")))
stringWriter1.write("8V8/6MgF|5t5=!h")
stringWriter2.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h")

# Test 14269
# --- translated method: test14269 ---
string0 = StringEscapeUtils.escapeJava("")
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("", JClass("CharSequence")))
stringWriter0.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h")

# Test 16390
# --- translated method: test16390 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("/", JClass("CharSequence")))
stringWriter2 = stringWriter1.append(JObject("/", JClass("CharSequence")))
charArray0 = new char[6]
charArray0[0] = 'M'
charArray0[1] = 'g'
charArray0[2] = 'U'
charArray0[3] = '<'
charArray0[4] = '0'
charArray0[5] = 'o'
stringWriter0.write(charArray0)
stringWriter1.close()
stringWriter0.write(12)
stringWriter2.close()
stringWriter2.write("/")
string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J")
string1 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 18927
# --- translated method: test18927 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 6641
# --- translated method: test6641 ---
stringWriter0 = StringWriter()
StringEscapeUtils.escapeJava(JObject(stringWriter0, JClass("java.io.Writer")), "k-x-a\"3?E@Po/ex")
stringEscapeUtils0 = StringEscapeUtils()
string0 = StringEscapeUtils.unescapeJavaScript("iCd>")
string1 = StringEscapeUtils.escapeSql("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("k-x-a\"3?E@Po/ex")

# Test 2108
# --- translated method: test2108 ---
string0 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h")
stringWriter1 = StringWriter(107)
stringWriter1.write("8V8/6MgF|5t5=!h")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h")

# Test 1104
# --- translated method: test1104 ---
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava("y*ec ,YzS*S&8SL")
stringEscapeUtils1 = StringEscapeUtils()
string1 = StringEscapeUtils.unescapeJava(JObject(None, JClass("java.lang.String")))
string2 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
stringWriter1 = stringWriter0.append('g')
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
stringEscapeUtils2 = StringEscapeUtils()
StringEscapeUtils.unescapeXml(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeCsv(JObject(stringWriter1, JClass("java.io.Writer")), "(hw;]|(b(%~IpJa")
charArray0 = new char[2]
charArray0[0] = ''
charArray0[1] = 'g'
stringWriter0.write(charArray0)
string3 = StringEscapeUtils.escapeJava(".Xu(DQ>I5Z")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 298
# --- translated method: test298 ---
string0 = StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.lang.String")))
stringWriter0 = StringWriter()
StringEscapeUtils.unescapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "k-x-a\"3?E@Po/ex")
string1 = StringEscapeUtils.escapeHtml("y[")
string2 = StringEscapeUtils.escapeJavaScript("y[")
string3 = "\\u0"
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "ykmJxmG5=(;/c")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeCsv(JObject(stringWriter0, JClass("java.io.Writer")), "")
charArray0 = new char[8]
charArray0[0] = 'Z'
charArray0[1] = '1'
charArray0[2] = ')'
charArray0[3] = '\"'
charArray0[4] = ''
charArray0[5] = '8'
charArray0[6] = 'r'
charArray0[7] = '\''
stringWriter0.write(charArray0)
string4 = StringEscapeUtils.escapeJava(string3)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("k-x-a\"3?E@Po/ex")

# Test 1650
# --- translated method: test1650 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("b+`/x.\"zK0X")

# Test 40
# --- translated method: test40_dup1 ---
string0 = StringEscapeUtils.unescapeXml("MwM?}SLUN+:]L")
string1 = StringEscapeUtils.escapeJava("The Writer must not be None")
writer0 = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJava(JObject(None, JClass("java.io.Writer")), "The Writer must not be None")

# Test 14151
# --- translated method: test14151 ---
string0 = StringEscapeUtils.escapeJava_original("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("_5X//MYN")

# Test 14945
# --- translated method: test14945 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +T14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +T14NP")

# Test 13981
# --- translated method: test13981 ---
string0 = StringEscapeUtils.unescapeJavaScript("y`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("y`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("y`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("y`\"0t/&k +14NP")

# Test 14611
# --- translated method: test14611 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(".jkwO8P(#)/\"jl=8x")

# Test 14327
# --- translated method: test14327 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("@6%Dl{\".7;=9/l")

# Test 14973
# --- translated method: test14973 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/6>D{\".7N=9?l")

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x")

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append('d')
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append('_')
stringWriter4 = stringWriter2.append('d')
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append('`')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 4469
# --- translated method: test4469 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP")
string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP")
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter(1207)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1078
stringWriter0.append(JObject("`\\\"0t\\/&k +14NP", JClass("CharSequence")), 1207, 1078)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('9')
stringWriter2 = stringWriter0.append('9')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 478
# --- translated method: test478 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('T')
string0 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeSql("YdF#=Epy")
stringEscapeUtils0 = StringEscapeUtils()
string2 = StringEscapeUtils.unescapeHtml("")
string3 = "\\u0"
string4 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeXml(string3)
stringWriter2 = StringWriter(13)
StringEscapeUtils.escapeJava(JObject(stringWriter2, JClass("java.io.Writer")), "")
string7 = StringEscapeUtils.escapeJava("[r?yl")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -18
stringWriter0.write("/", (-18), (-18))
} catch(Throwable t) {
verifyOracleException(t)

# Test 80
# --- translated method: test80 ---
string0 = "4gV:}mb1+e#cc4/]~"
string1 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~")
string2 = StringEscapeUtils.escapeJavaScript("4gV:}mb1+e#cc4/]~")
stringWriter0 = StringWriter()
string3 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~")
int0 = 3312
int1 = 19
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2467
stringWriter0.write("", 147, (-2467))
} catch(Throwable t) {
verifyOracleException(t)

# Test 14973
# --- translated method: test14973 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/6>D{\".7N=9?l")

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x")

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append('d')
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append('_')
stringWriter4 = stringWriter2.append('d')
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append('`')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 4469
# --- translated method: test4469 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP")
string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP")
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter(1207)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1078
stringWriter0.append(JObject("`\\\"0t\\/&k +14NP", JClass("CharSequence")), 1207, 1078)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('9')
stringWriter2 = stringWriter0.append('9')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 478
# --- translated method: test478 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('T')
string0 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeSql("YdF#=Epy")
stringEscapeUtils0 = StringEscapeUtils()
string2 = StringEscapeUtils.unescapeHtml("")
string3 = "\\u0"
string4 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeXml(string3)
stringWriter2 = StringWriter(13)
StringEscapeUtils.escapeJava(JObject(stringWriter2, JClass("java.io.Writer")), "")
string7 = StringEscapeUtils.escapeJava("[r?yl")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -18
stringWriter0.write("/", (-18), (-18))
} catch(Throwable t) {
verifyOracleException(t)

# Test 80
# --- translated method: test80 ---
string0 = "4gV:}mb1+e#cc4/]~"
string1 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~")
string2 = StringEscapeUtils.escapeJavaScript("4gV:}mb1+e#cc4/]~")
stringWriter0 = StringWriter()
string3 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~")
int0 = 3312
int1 = 19
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2467
stringWriter0.write("", 147, (-2467))

# Test 15311
# --- translated method: test15311 ---
stringWriter0 = StringWriter()
string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/6>Dl{\".N=9/")

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x")

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append('d')
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append('_')
stringWriter4 = stringWriter2.append('d')
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append('`')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 4469
# --- translated method: test4469 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP")
string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP")
stringEscapeUtils0 = StringEscapeUtils()
stringWriter0 = StringWriter(1207)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1078
stringWriter0.append(JObject("`\\\"0t\\/&k +14NP", JClass("CharSequence")), 1207, 1078)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('9')
stringWriter2 = stringWriter0.append('9')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 478
# --- translated method: test478 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('T')
string0 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
StringEscapeUtils.escapeJava(JObject(stringWriter1, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.escapeSql("YdF#=Epy")
stringEscapeUtils0 = StringEscapeUtils()
string2 = StringEscapeUtils.unescapeHtml("")
string3 = "\\u0"
string4 = StringEscapeUtils.unescapeXml(JObject(None, JClass("java.lang.String")))
string5 = StringEscapeUtils.unescapeCsv(JObject(None, JClass("java.lang.String")))
string6 = StringEscapeUtils.unescapeXml(string3)
stringWriter2 = StringWriter(13)
StringEscapeUtils.escapeJava(JObject(stringWriter2, JClass("java.io.Writer")), "")
string7 = StringEscapeUtils.escapeJava("[r?yl")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -18
stringWriter0.write("/", (-18), (-18))
} catch(Throwable t) {
verifyOracleException(t)

# Test 15218
# --- translated method: test15218 ---
stringWriter0 = StringWriter()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13876
# --- translated method: test13876 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x")

# Test 5102
# --- translated method: test5102 ---
string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP")
string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP")
string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 4741
# --- translated method: test4741 ---
stringWriter0 = StringWriter(2160)
stringWriter0.write("")
stringWriter1 = stringWriter0.append('d')
stringWriter2 = StringWriter()
stringWriter3 = stringWriter2.append('_')
stringWriter4 = stringWriter2.append('d')
string0 = "\\u000"
string1 = StringEscapeUtils.escapeJava("")
stringEscapeUtils0 = StringEscapeUtils()
StringEscapeUtils.escapeCsv(JObject(stringWriter4, JClass("java.io.Writer")), string0)
stringWriter5 = stringWriter4.append('`')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 1838
# --- translated method: test1838 ---
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('9')
stringWriter2 = stringWriter0.append('9')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 76
# --- translated method: test76 ---
string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP")
string1 = "9i&"
string2 = StringEscapeUtils.unescapeHtml("9i&")
writer0 = None
string3 = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJava(JObject(None, JClass("java.io.Writer")), JObject(None, JClass("java.lang.String")))

# Test 2683
# --- translated method: test2683 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("`\"0t/&k +14NP")

# Test 13635
# --- translated method: test13635 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/b1+! &p7{2S")

# Test 13351
# --- translated method: test13351 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("g/rU.1}fCDD+zK7 /`")

# Test 11561
# --- translated method: test11561 ---
string0 = StringEscapeUtils.escapeXml("")
string1 = StringEscapeUtils.escapeJava("")
stringWriter0 = StringWriter(1581)
stringWriter1 = stringWriter0.append('~')
StringEscapeUtils.escapeXml(JObject(stringWriter1, JClass("java.io.Writer")), "")
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 12408
# --- translated method: test12408 ---
string0 = StringEscapeUtils.escapeJava_original("/")
stringWriter0 = StringWriter(15)
StringEscapeUtils.unescapeXml(JObject(stringWriter0, JClass("java.io.Writer")), "/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13358
# --- translated method: test13358 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 11117
# --- translated method: test11117 ---
string0 = StringEscapeUtils.escapeJava_original("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 13538
# --- translated method: test13538 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("e~xv/N_4k%z&f6")

# Test 1074
# --- translated method: test1074 ---
stringWriter0 = StringWriter()
stringWriter0.flush()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'")

# Test 447
# --- translated method: test447 ---
string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/")
stringWriter0 = StringWriter()
stringWriter0.write("", 0, 0)
charArray0 = new char[9]
charArray0[0] = ')'
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJavaScript(JObject(None, JClass("java.io.Writer")), "]##?|.U")
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38 ---
string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/")
stringWriter0 = StringWriter()
string1 = ""
stringWriter0.write("", 0, 0)
char0 = ')'
string2 = ";"
charArray0 = new char[9]
charArray0[0] = ')'
charArray0[1] = ')'
charArray0[2] = ')'
charArray0[3] = ')'
charArray0[4] = ')'
charArray0[5] = 'g'
charArray0[6] = ')'
charArray0[7] = ')'
charArray0[8] = ')'
stringWriter0.write(charArray0)
int0 = (-51)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -51
stringWriter0.write(";", 0, (-51))
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20 ---
string0 = "Zhk"
string1 = StringEscapeUtils.escapeJava_original("Zhk")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('(')
int0 = (-1795)
int1 = 894
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1795
stringWriter1.append(JObject("Zhk", JClass("CharSequence")), (-1795), 894)
} catch(Throwable t) {
verifyOracleException(t)

# Test 16
# --- translated method: test16 ---
stringWriter0 = StringWriter()
stringWriter0.flush()
stringWriter0.close()
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "f<j`|n8")
string0 = StringEscapeUtils.unescapeCsv("f<j`|n8")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4448
stringWriter0.write("M:wXX5q", 2224, 2224)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
string0 = StringEscapeUtils.escapeJava_original("")
string1 = StringEscapeUtils.escapeXml("")
string2 = StringEscapeUtils.unescapeJavaScript("")
stringWriter0 = StringWriter(0)
string3 = StringEscapeUtils.unescapeJavaScript("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -853
stringWriter0.append(JObject("", JClass("CharSequence")), 0, (-853))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'")

# Test 38
# --- translated method: test38 ---
string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/")
stringWriter0 = StringWriter()
string1 = ""
stringWriter0.write("", 0, 0)
char0 = ')'
string2 = ";"
charArray0 = new char[9]
charArray0[0] = ')'
charArray0[1] = ')'
charArray0[2] = ')'
charArray0[3] = ')'
charArray0[4] = ')'
charArray0[5] = 'g'
charArray0[6] = ')'
charArray0[7] = ')'
charArray0[8] = ')'
stringWriter0.write(charArray0)
int0 = (-51)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -51
stringWriter0.write(";", 0, (-51))
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20 ---
string0 = "Zhk"
string1 = StringEscapeUtils.escapeJava_original("Zhk")
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append('(')
int0 = (-1795)
int1 = 894
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1795
stringWriter1.append(JObject("Zhk", JClass("CharSequence")), (-1795), 894)
} catch(Throwable t) {
verifyOracleException(t)

# Test 16
# --- translated method: test16 ---
stringWriter0 = StringWriter()
stringWriter0.flush()
stringWriter0.close()
StringEscapeUtils.escapeJavaScript(JObject(stringWriter0, JClass("java.io.Writer")), "f<j`|n8")
string0 = StringEscapeUtils.unescapeCsv("f<j`|n8")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4448
stringWriter0.write("M:wXX5q", 2224, 2224)
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10 ---
string0 = StringEscapeUtils.escapeJava_original("")
string1 = StringEscapeUtils.escapeXml("")
string2 = StringEscapeUtils.unescapeJavaScript("")
stringWriter0 = StringWriter(0)
string3 = StringEscapeUtils.unescapeJavaScript("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -853
stringWriter0.append(JObject("", JClass("CharSequence")), 0, (-853))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'")

# Test 3461
# --- translated method: test3461 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'")

# Test 20976
# --- translated method: test20976 ---
string0 = StringEscapeUtils.escapeJavaScript("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 14557
# --- translated method: test14557 ---
string0 = StringEscapeUtils.escapeJavaScript("M/-fx.3]D_d\"J;")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("M/-fx.3]D_d\"J;")

# Test 20454
# --- translated method: test20454 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("IR8CmB.q!'kn,/")

# Test 16408
# --- translated method: test16408 ---
string0 = StringEscapeUtils.escapeJava("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 20824
# --- translated method: test20824 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 20277
# --- translated method: test20277 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("ZcVa/9Nq40Hev^0t")

# Test 20869
# --- translated method: test20869 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("IR8CmB.q'kn,'/")

# Test 9189
# --- translated method: test9189 ---
string0 = StringEscapeUtils.escapeJavaScript("4/UGJo#hO6_gs2*R")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("4/UGJo#hO6_gs2*R")

# Test 3876
# --- translated method: test3876 ---
writer0 = None
stringWriter0 = StringWriter(32)
StringEscapeUtils.escapeHtml(JObject(stringWriter0, JClass("java.io.Writer")), "")
string0 = StringEscapeUtils.escapeJava(JObject(None, JClass("java.lang.String")))
string1 = StringEscapeUtils.unescapeHtml("_:`m\"g v\"QY7s")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Writer must not be null
StringEscapeUtils.escapeJava(JObject(None, JClass("java.io.Writer")), "_:`m\"g v\"QY7s")

# Test 20141
# --- translated method: test20141 ---
string0 = StringEscapeUtils.escapeJava_original("/")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("/")

# Test 20261
# --- translated method: test20261 ---
string0 = StringEscapeUtils.escapeJava(" \t\r\n\b")
stringWriter0 = StringWriter()
string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b")
string2 = StringEscapeUtils.escapeJava_original("2 Ve$\"2ev]e(")
string3 = StringEscapeUtils.escapeJava_original("_iDQ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
StringEscapeUtils.escapeJava("Q1WGi)}/oR^2V0")
