# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_41\PassingTests.java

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
from java.lang.reflect import Array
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
from java.util import Spliterator
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
from java.util.function import Function
from java.util.function import Predicate
from java.util.function import UnaryOperator
from java.util.stream import Stream
from org.apache.commons.lang import ClassUtils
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

# Test 7205
# --- translated method: test7205 ---
string0 = ""
class0 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.Object")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 4)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class1
classArray0[3] = class0
boolean0 = Boolean(False)
object0 = Object()
object1 = Object()
string2 = ClassUtils.getShortClassName_orig(boolean0, "java.lang")
object2 = Object()
string3 = ClassUtils.getPackageName(object2, "<95:,y2o,.JFloat(0)<")
string4 = ClassUtils.getPackageCanonicalName(class2)
string5 = ClassUtils.getShortClassName("[java.lang.String")

# Test 7478
# --- translated method: test7478 ---
string0 = ""
string1 = ClassUtils.getShortCanonicalName("")
class0 = JClass("java.lang.Object")
string2 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.Object")
boolean0 = Boolean(False)
object0 = Object()
string3 = "[java.lang.Class"
object1 = Object()
string4 = ClassUtils.getPackageName(object1, "[java.lang.Class")
object2 = Object()
string5 = ClassUtils.getPackageName(object2, "<95:,y2o,.JFloat(0)<")
string6 = ClassUtils.getPackageCanonicalName(class2)
string7 = ClassUtils.getShortClassName("[java.lang.String")

# Test 5990
# --- translated method: test5990 ---
string0 = ""
string1 = ClassUtils.getShortCanonicalName("")
class0 = JClass("java.lang.Object")
string2 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.Object")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 4)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class1
classArray0[3] = class1
boolean0 = Boolean(False)
object0 = Object()
string3 = "[java.lang.Class"
object1 = Object()
string4 = ClassUtils.getPackageName(object1, "[java.lang.Class")
object2 = Object()
string5 = ClassUtils.getPackageName(object2, "<95:,y2o,.JFloat(0)<")
string6 = ClassUtils.getPackageCanonicalName(class2)
string7 = ClassUtils.getShortClassName("[java.lang.String")

# Test 4956
# --- translated method: test4956 ---
string0 = ClassUtils.getShortCanonicalName("")
class0 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.Object")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 4)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class1
classArray0[3] = class1
boolean0 = Boolean(False)
object0 = Object()
object1 = Object()
string2 = ClassUtils.getPackageName(object1, "[java.lang.Class")
object2 = Object()
string3 = ClassUtils.getPackageName(object2, "<95:,y2o,.JFloat(0)<")
string4 = ClassUtils.getPackageCanonicalName(class2)
string5 = ClassUtils.getShortClassName("[java.lang.String")

# Test 5830
# --- translated method: test5830 ---
string0 = ""
string1 = ClassUtils.getShortCanonicalName("")
class0 = JClass("java.lang.Object")
string2 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.Object")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 4)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class1
classArray0[3] = class1
boolean0 = Boolean(False)
object0 = Object()
object1 = Object()
string3 = ClassUtils.getPackageName(object1, "[java.lang.Class")
object2 = Object()
string4 = ClassUtils.getPackageName(object2, "<95:,y2o,.JFloat(0)<")
string5 = ClassUtils.getPackageCanonicalName(class2)
string6 = ClassUtils.getShortClassName("[java.lang.String")

# Test 7425
# --- translated method: test7425 ---
object0 = Object()
string0 = ClassUtils.getShortClassName(object0, "")

# Test 5784
# --- translated method: test5784 ---
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, "")
string1 = ClassUtils.getShortClassName("")
class0 = JClass("java.lang.String")
string2 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class1)
string3 = ClassUtils.getPackageCanonicalName(JObject("", JClass("java.lang.Object")), "[sun.misc.Launcher$AppClassLoader")
object1 = Object()
object2 = Object()
object3 = Object()
string4 = ClassUtils.getShortClassName(object3, JObject(None, JClass("java.lang.String")))
string5 = ClassUtils.getPackageCanonicalName("Object")
string6 = ClassUtils.getPackageCanonicalName(object3, "")
classArray0 = (Class<String>[]) Array.newInstance(JClass("Class"), 3)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class0
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, False)
class2 = JClass("java.lang.Object")
string7 = ClassUtils.getShortClassName(class2)

# Test 7396
# --- translated method: test7396 ---
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader1 = classLoader0.getParent()
classLoader2 = classLoader1.getParent()
string0 = ClassUtils.getShortCanonicalName("_&$.bZ7q")
string1 = ClassUtils.getShortClassName(JObject(classLoader1, JClass("java.lang.Object")), "k5O=")

# Test 3996
# --- translated method: test3996 ---
classArray0 = (Class<String>[]) Array.newInstance(JClass("Class"), 6)
class0 = JClass("java.lang.String")
classArray0[1] = class0
class1 = JClass("java.lang.String")
object0 = Object()
string0 = ClassUtils.getPackageName(object0, "")
string1 = ClassUtils.getPackageName(JObject(class1, JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
class2 = JClass("java.lang.String")
string2 = ClassUtils.getPackageCanonicalName(class2)
string3 = ClassUtils.getShortClassName("org.apache.commons.lang.builder.ToStringStyle$NoFieldNameToStringStyle")
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
boolean0 = ClassUtils.isAssignable(classArray1, classArray0, True)
string4 = ClassUtils.getPackageCanonicalName("s hZky*\"0 3o6.YE_/")
string5 = ClassUtils.getShortClassName("java.lang")

# Test 2861
# --- translated method: test2861 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
Class<?>[] classArray0 = ClassUtils.primitivesToWrappers((Class<?>[]) None)
string0 = "5pVL*#BhLx"
string1 = ClassUtils.getPackageName("5pVL*#BhLx")
string2 = ClassUtils.getPackageCanonicalName("5pVL*#BhLx")
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isInnerClass(class1)
Class<?> class2 = ClassUtils.wrapperToPrimitive(class1)
boolean1 = ClassUtils.isAssignable((Class<?>[]) None, (Class<?>[]) None)
string3 = ClassUtils.getShortClassName("")

# Test 3156
# --- translated method: test3156 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
Class<?>[] classArray0 = ClassUtils.primitivesToWrappers((Class<?>[]) None)
string0 = "5pVL*#BhLx"
string1 = ClassUtils.getPackageCanonicalName("5pVL*#BhLx")
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isInnerClass(class1)
Class<?> class2 = ClassUtils.wrapperToPrimitive(class1)
boolean1 = ClassUtils.isAssignable((Class<?>[]) None, (Class<?>[]) None)
string2 = ClassUtils.getShortClassName("")

# Test 796
# --- translated method: test796 ---
string0 = ClassUtils.INNER_CLASS_SEPARATOR
string1 = ClassUtils.getShortCanonicalName("$")
string2 = ClassUtils.getShortClassName(JObject(".", JClass("java.lang.Object")), ", Length: ")

# Test 282
# --- translated method: test282 ---
class0 = JClass("java.lang.String")
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortClassName(class0)
classLoader0 = ClassLoader.getSystemClassLoader()
string1 = ClassUtils.getShortClassName(JObject(classLoader0, JClass("java.lang.Object")), "String")

# Test 40
# --- translated method: test40 ---
class0 = JClass("java.lang.String")
boolean0 = True
boolean1 = ClassUtils.isAssignable(class0, class0, True)
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortClassName(class0)
classLoader0 = ClassLoader.getSystemClassLoader()
string1 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "String")

# Test 26
# --- translated method: test26 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getPackageCanonicalName(class0)
string1 = ClassUtils.getShortCanonicalName("org.apache.commons.lang")
string2 = ClassUtils.getShortClassName(JObject("lang", JClass("java.lang.Object")), ", Length: ")

# Test 7941
# --- translated method: test7941 ---
string0 = ClassUtils.PACKAGE_SEPARATOR
string1 = ClassUtils.getShortClassName(".")

# Test 7382
# --- translated method: test7382 ---
string0 = "87=^f@;W~im;A_HE$."
string1 = ClassUtils.getShortClassName("87=^f@;W~im;A_HE$.")

# Test 5029
# --- translated method: test5029 ---
string0 = "87=^f@;W~im;A_HE$."
string1 = ClassUtils.getShortClassName("87=^f@;W~im;A_HE$.")

# Test 32
# --- translated method: test32 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageCanonicalName(class0)
string1 = ClassUtils.getShortClassName(class0)
class1 = JClass("org.apache.commons.lang.ClassUtils")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class1)
list1 = ClassUtils.convertClassesToClassNames(list0)
string2 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "Object")
class2 = JClass("java.lang.Object")
string3 = ClassUtils.getShortClassName(class2)

# Test 28
# --- translated method: test28 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
string0 = ClassUtils.getShortClassName("")
class1 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageCanonicalName(class1)
class2 = JClass("org.apache.commons.lang.ClassUtils")
Class<?> class3 = ClassUtils.wrapperToPrimitive(class2)
string2 = ClassUtils.getShortClassName(class0)
List<Class<?>> list1 = ClassUtils.getAllSuperclasses(class0)
string3 = ClassUtils.getPackageCanonicalName((Class<?>) None)
Class<?> class4 = ClassUtils.primitiveToWrapper(class1)
string4 = ClassUtils.getShortClassName(class2)

# Test 6488
# --- translated method: test6488 ---
class0 = JClass("java.lang.String")
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class1, True)
class2 = JClass("java.lang.String")
class3 = JClass("java.lang.Object")
boolean1 = ClassUtils.isAssignable(class2, class3, True)
object0 = Object()
string0 = ClassUtils.getShortCanonicalName(JObject(None, JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
classUtils0 = ClassUtils()
string1 = ClassUtils.getShortClassName(JObject("I, JClass("java.lang.Object")),]wXA%}%&", "u+?bUrTKT.bj")

# Test 7423
# --- translated method: test7423 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 6)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
class2 = JClass("java.lang.Object")
classArray0[2] = class2
class3 = JClass("java.lang.Object")
classArray0[3] = class3
class4 = JClass("java.lang.Object")
classArray0[4] = class4
class5 = JClass("java.lang.Object")
classArray0[5] = class5
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
classUtils0 = ClassUtils()
boolean1 = ClassUtils.isAssignable(class0, class0)
string0 = ClassUtils.getPackageCanonicalName(JObject("mg#mj[5u0", JClass("java.lang.Object")), "[-B")
object0 = Object()
string1 = ClassUtils.getShortClassName_orig(object0, ".")
string2 = ClassUtils.getShortClassName(class0)
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
string3 = ClassUtils.getShortCanonicalName("MbJU#zGNJX$>oN")
string4 = ClassUtils.getShortClassName(JObject(classUtils0, JClass("java.lang.Object")), "")

# Test 1468
# --- translated method: test1468 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isAssignable(class0, class0)
string0 = ClassUtils.getShortClassName("R$")

# Test 72
# --- translated method: test72 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 6)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
class2 = JClass("java.lang.Object")
classArray0[2] = class2
class3 = JClass("java.lang.Object")
classArray0[3] = class3
class4 = JClass("java.lang.Object")
classArray0[4] = class4
class5 = JClass("java.lang.Object")
classArray0[5] = class5
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
classUtils0 = ClassUtils()
boolean1 = ClassUtils.isAssignable(class0, class0)
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, ".")
string1 = ClassUtils.getShortClassName(class0)
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
string2 = ClassUtils.getShortCanonicalName("MbJU#zGNJX$>oN")
string3 = ClassUtils.getShortClassName(JObject(classUtils0, JClass("java.lang.Object")), "")

# Test 34
# --- translated method: test34 ---
string0 = ClassUtils.getShortClassName("")

# Test 24
# --- translated method: test24 ---
classArray0 = (Class<ClassUtils>[]) Array.newInstance(JClass("Class"), 6)
class0 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[0] = class0
class1 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[1] = class1
class2 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[2] = class2
class3 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[3] = class3
class4 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[4] = class4
class5 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[5] = class5
boolean0 = ClassUtils.isAssignable(classArray0, classArray0)
class6 = JClass("org.apache.commons.lang.ClassUtils")
boolean1 = ClassUtils.isAssignable(class6, class0, True)
class7 = JClass("java.lang.Object")
class8 = JClass("java.lang.Object")
boolean2 = ClassUtils.isAssignable(class7, class8, False)
object0 = Object()
string0 = ClassUtils.getShortCanonicalName(object0, "")
classUtils0 = ClassUtils()
string1 = ClassUtils.getShortClassName(JObject(classUtils0, JClass("java.lang.Object")), "[]")

# Test 22
# --- translated method: test22 ---
string0 = ClassUtils.getPackageName("[!")
string1 = ClassUtils.getPackageName(JObject("[!", JClass("java.lang.Object")), "[!")
string2 = ClassUtils.getShortClassName("[!")

# Test 254
# --- translated method: test254 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
class1 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class1)

# Test 80
# --- translated method: test80 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
class1 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getPackageCanonicalName(class1)
class2 = JClass("java.lang.Object")
Class<?> class3 = ClassUtils.wrapperToPrimitive(class2)
string1 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "org.apache.commons.lang")

# Test 10
# --- translated method: test10 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
class1 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class1)
string1 = ClassUtils.getPackageName(JObject(None, JClass("java.lang.Object")), "`Gs9")
string2 = ClassUtils.getShortCanonicalName(JObject(class0, JClass("java.lang.Object")), "`Gs9")
boolean0 = ClassUtils.isAssignable(class0, class1, False)
string3 = ClassUtils.getShortClassName("Class")

# Test 7780
# --- translated method: test7780 ---
class0 = JClass("java.lang.String")
string0 = ClassUtils.getShortClassName(class0)
string1 = ClassUtils.getPackageCanonicalName("GyR{m>dxpI3T")
classLoader0 = ClassLoader.getSystemClassLoader()
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
string2 = ClassUtils.getPackageName("java.vm.name")
object0 = Object()
object1 = Object()
object2 = Object()
string3 = ClassUtils.getShortClassName_orig(object2, JObject(None, JClass("java.lang.String")))
string4 = ClassUtils.getShortClassName("=")
object3 = Object()
string5 = ClassUtils.getShortClassName(object3, JObject(None, JClass("java.lang.String")))

# Test 6480
# --- translated method: test6480 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)
string1 = ClassUtils.getPackageCanonicalName("ClassUtils")
classLoader0 = ClassLoader.getSystemClassLoader()
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
string2 = ClassUtils.getPackageName("java.vm.name")
object0 = Object()
object1 = Object()
string3 = ClassUtils.getShortClassName_orig(object1, "%UM?#")
string4 = ClassUtils.getShortClassName("Y;A/sivlkbr[L9ww")
string5 = ClassUtils.getShortClassName(JObject(classLoader0, JClass("java.lang.Object")), "k.~Q~Ew15,/")

# Test 3080
# --- translated method: test3080 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)
string1 = ClassUtils.getPackageCanonicalName("ClassUtils")
classLoader0 = ClassLoader.getSystemClassLoader()
classUtils0 = ClassUtils()
classLoader1 = ClassLoader.getSystemClassLoader()
classLoader2 = classLoader1.getParent()
classLoader2.setClassAssertionStatus("", False)
classLoader3 = ClassLoader.getSystemClassLoader()
classLoader4 = classLoader2.getParent()
classLoader0.clearAssertionStatus()
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
classUtils1 = ClassUtils()
string2 = ClassUtils.getPackageName((Class<?>) None)
class2 = JClass("java.lang.String")
string3 = ClassUtils.getShortClassName(class2)

# Test 1161
# --- translated method: test1161 ---
string0 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "java.vendor.url")

# Test 1020
# --- translated method: test1020 ---
string0 = ClassUtils.getShortClassName("&`+$g")
string1 = ClassUtils.getShortCanonicalName("&`+$g")
classArray0 = (Class<String>[]) Array.newInstance(JClass("Class"), 1)
class0 = JClass("java.lang.String")
classArray0[0] = class0
object0 = Object()
string2 = ClassUtils.getShortCanonicalName(object0, "<XYRU*Hi=JLong(18)")
class1 = JClass("java.lang.String")
Class<?> class2 = ClassUtils.wrapperToPrimitive(class1)
string3 = ClassUtils.getPackageName("2;3?={l")
string4 = ClassUtils.getShortCanonicalName("Can't find a public method for ")
string5 = ClassUtils.getShortClassName("Can'tfindapublicmethodfor")

# Test 586
# --- translated method: test586 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)

# Test 435
# --- translated method: test435 ---
class0 = JClass("java.lang.String")
boolean0 = ClassUtils.isAssignable(class0, class0)
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortCanonicalName("$")
# Declared exception: java.lang.ClassNotFoundException
# /
ClassUtils.getClass(".", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 50
# --- translated method: test50 ---
string0 = "1.1"
string1 = ClassUtils.getPackageName("1.1")
# Declared exception: java.lang.ClassNotFoundException
# Class '1.class' should be in target project, but could not be found!
ClassUtils.getClass("1", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 44
# --- translated method: test44 ---
string0 = ClassUtils.getShortCanonicalName("3x#$ZA I]%e")
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader0.setClassAssertionStatus("3x#.ZAI]%e", False)
classLoader0.setDefaultAssertionStatus(False)
# Declared exception: java.lang.ClassNotFoundException
# B#eczUEN&f@},
ClassUtils.getClass(classLoader0, "B#eczUEN&f@},")
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
class1 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class1)
string1 = ClassUtils.getShortClassName("java.lang")
object0 = Object()
string2 = ClassUtils.getPackageName(object0, "lang")
class2 = JClass("org.apache.commons.lang.ClassUtils")
string3 = ClassUtils.getShortClassName(class2)

# Test 18
# --- translated method: test18 ---
string0 = ClassUtils.getShortCanonicalName(JObject(None, JClass("java.lang.String")))
string1 = ClassUtils.getPackageCanonicalName("")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 1)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
boolean1 = ClassUtils.isAssignable(classArray1, classArray0, True)
object0 = Object()
string2 = ClassUtils.getShortClassName(object0, "$@`9gk")

# Test 16
# --- translated method: test16 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 3)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
class2 = JClass("java.lang.Object")
classArray0[2] = class2
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
Class<?>[] classArray2 = ClassUtils.toClass(classArray0)
boolean0 = ClassUtils.isAssignable(class0, class0)
classUtils0 = ClassUtils()
string0 = ClassUtils.getPackageCanonicalName(class0)
string1 = ClassUtils.getPackageCanonicalName("_9P<Gy(\bhCyF")
string2 = ClassUtils.getShortClassName_orig(class0, JObject(None, JClass("java.lang.String")))
string3 = ClassUtils.getShortClassName_orig(class0, "byte")
class3 = JClass("java.lang.Object")
string4 = ClassUtils.getPackageCanonicalName(class3)
string5 = ClassUtils.getPackageName("Oz;VL")
# Declared exception: java.lang.ClassNotFoundException
# Class '$.class' should be in target project, but could not be found!
ClassUtils.getClass("$", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 14
# --- translated method: test14 ---
object0 = Object()
string0 = "E'IO A:<upQ[QcT"
string1 = ClassUtils.getShortCanonicalName(object0, "E'IO A:<upQ[QcT")
class0 = JClass("java.lang.Object")
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class1)
string2 = ClassUtils.getShortClassName("Object")
string3 = ClassUtils.getShortCanonicalName("#6s_)^^g20}")
boolean1 = True
boolean2 = ClassUtils.isAssignable(class1, class1, True)
classUtils0 = ClassUtils()
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader0.setClassAssertionStatus("Sqnx&u}U.&1T", False)
boolean3 = ClassUtils.isAssignable(class1, class1)
classLoader1 = classLoader0.getParent()
string4 = ClassUtils.getShortClassName(object0, "")

# Test 6480
# --- translated method: test6480 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)
string1 = ClassUtils.getPackageCanonicalName("ClassUtils")
classLoader0 = ClassLoader.getSystemClassLoader()
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
string2 = ClassUtils.getPackageName("java.vm.name")
object0 = Object()
object1 = Object()
string3 = ClassUtils.getShortClassName_orig(object1, "%UM?#")
string4 = ClassUtils.getShortClassName("Y;A/sivlkbr[L9ww")
string5 = ClassUtils.getShortClassName(JObject(classLoader0, JClass("java.lang.Object")), "k.~Q~Ew15,/")

# Test 3080
# --- translated method: test3080 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)
string1 = ClassUtils.getPackageCanonicalName("ClassUtils")
classLoader0 = ClassLoader.getSystemClassLoader()
classUtils0 = ClassUtils()
classLoader1 = ClassLoader.getSystemClassLoader()
classLoader2 = classLoader1.getParent()
classLoader2.setClassAssertionStatus("", False)
classLoader3 = ClassLoader.getSystemClassLoader()
classLoader4 = classLoader2.getParent()
classLoader0.clearAssertionStatus()
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
classUtils1 = ClassUtils()
string2 = ClassUtils.getPackageName((Class<?>) None)
class2 = JClass("java.lang.String")
string3 = ClassUtils.getShortClassName(class2)

# Test 1161
# --- translated method: test1161 ---
string0 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "java.vendor.url")

# Test 1020
# --- translated method: test1020 ---
string0 = ClassUtils.getShortClassName("&`+$g")
string1 = ClassUtils.getShortCanonicalName("&`+$g")
classArray0 = (Class<String>[]) Array.newInstance(JClass("Class"), 1)
class0 = JClass("java.lang.String")
classArray0[0] = class0
object0 = Object()
string2 = ClassUtils.getShortCanonicalName(object0, "<XYRU*Hi=JLong(18)")
class1 = JClass("java.lang.String")
Class<?> class2 = ClassUtils.wrapperToPrimitive(class1)
string3 = ClassUtils.getPackageName("2;3?={l")
string4 = ClassUtils.getShortCanonicalName("Can't find a public method for ")
string5 = ClassUtils.getShortClassName("Can'tfindapublicmethodfor")

# Test 586
# --- translated method: test586 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)

# Test 435
# --- translated method: test435 ---
class0 = JClass("java.lang.String")
boolean0 = ClassUtils.isAssignable(class0, class0)
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortCanonicalName("$")
# Declared exception: java.lang.ClassNotFoundException
# /
ClassUtils.getClass(".", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 50
# --- translated method: test50 ---
string0 = "1.1"
string1 = ClassUtils.getPackageName("1.1")
# Declared exception: java.lang.ClassNotFoundException
# Class '1.class' should be in target project, but could not be found!
ClassUtils.getClass("1", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 44
# --- translated method: test44 ---
string0 = ClassUtils.getShortCanonicalName("3x#$ZA I]%e")
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader0.setClassAssertionStatus("3x#.ZAI]%e", False)
classLoader0.setDefaultAssertionStatus(False)
# Declared exception: java.lang.ClassNotFoundException
# B#eczUEN&f@},
ClassUtils.getClass(classLoader0, "B#eczUEN&f@},")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1020
# --- translated method: test1020 ---
string0 = ClassUtils.getShortClassName("&`+$g")
string1 = ClassUtils.getShortCanonicalName("&`+$g")
classArray0 = (Class<String>[]) Array.newInstance(JClass("Class"), 1)
class0 = JClass("java.lang.String")
classArray0[0] = class0
object0 = Object()
string2 = ClassUtils.getShortCanonicalName(object0, "<XYRU*Hi=JLong(18)")
class1 = JClass("java.lang.String")
Class<?> class2 = ClassUtils.wrapperToPrimitive(class1)
string3 = ClassUtils.getPackageName("2;3?={l")
string4 = ClassUtils.getShortCanonicalName("Can't find a public method for ")
string5 = ClassUtils.getShortClassName("Can'tfindapublicmethodfor")

# Test 586
# --- translated method: test586 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)

# Test 435
# --- translated method: test435 ---
class0 = JClass("java.lang.String")
boolean0 = ClassUtils.isAssignable(class0, class0)
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortCanonicalName("$")
# Declared exception: java.lang.ClassNotFoundException
# /
ClassUtils.getClass(".", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 50
# --- translated method: test50 ---
string0 = "1.1"
string1 = ClassUtils.getPackageName("1.1")
# Declared exception: java.lang.ClassNotFoundException
# Class '1.class' should be in target project, but could not be found!
ClassUtils.getClass("1", True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 44
# --- translated method: test44 ---
string0 = ClassUtils.getShortCanonicalName("3x#$ZA I]%e")
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader0.setClassAssertionStatus("3x#.ZAI]%e", False)
classLoader0.setDefaultAssertionStatus(False)
# Declared exception: java.lang.ClassNotFoundException
# B#eczUEN&f@},
ClassUtils.getClass(classLoader0, "B#eczUEN&f@},")

# Test 586
# --- translated method: test586 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)

# Test 38
# --- translated method: test38 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
class1 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class1)
string1 = ClassUtils.getShortClassName("java.lang")
object0 = Object()
string2 = ClassUtils.getPackageName(object0, "lang")
class2 = JClass("org.apache.commons.lang.ClassUtils")
string3 = ClassUtils.getShortClassName(class2)

# Test 18
# --- translated method: test18 ---
string0 = ClassUtils.getShortCanonicalName(JObject(None, JClass("java.lang.String")))
string1 = ClassUtils.getPackageCanonicalName("")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 1)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
boolean1 = ClassUtils.isAssignable(classArray1, classArray0, True)
object0 = Object()
string2 = ClassUtils.getShortClassName(object0, "$@`9gk")

# Test 10
# --- translated method: test10_dup1 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(class0)

# Test 7038
# --- translated method: test7038 ---
class0 = JClass("java.lang.String")
boolean0 = ClassUtils.isInnerClass(class0)
object0 = Object()
string0 = ClassUtils.getShortClassName(object0, "[lassUtils")

# Test 26
# --- translated method: test26_dup1 ---
string0 = ClassUtils.getPackageName("]D-")
classArray0 = (Class<ClassUtils>[]) Array.newInstance(JClass("Class"), 3)
class0 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[0] = class0
class1 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[1] = class1
class2 = JClass("org.apache.commons.lang.ClassUtils")
classArray0[2] = class2
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
string1 = None
string2 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.String")))

# Test 9730
# --- translated method: test9730 ---
string0 = ClassUtils.getShortClassName("")
class0 = JClass("java.lang.Object")
string1 = ClassUtils.getShortClassName(class0)
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
object0 = Object()
object1 = Object()
string2 = ClassUtils.getShortClassName(JObject("int", JClass("java.lang.Object")), "")
string3 = ClassUtils.getPackageName(JObject("", JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
class1 = JClass("java.lang.Object")
string4 = ClassUtils.getShortClassName(class1)
string5 = ClassUtils.getPackageName("String")
list1 = ClassUtils.convertClassesToClassNames(list0)
List<Class<?>> list2 = ClassUtils.convertClassNamesToClasses(list1)
string6 = ClassUtils.getPackageCanonicalName(JObject(None, JClass("java.lang.String")))
string7 = ClassUtils.getShortClassName("[")

# Test 6597
# --- translated method: test6597 ---
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader1 = ClassLoader.getSystemClassLoader()
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class0)
string1 = ClassUtils.getShortClassName(JObject(classLoader0, JClass("java.lang.Object")), "java.lang")

# Test 2493
# --- translated method: test2493 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortClassName("$")

# Test 26
# --- translated method: test26_dup2 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.primitiveToWrapper(class0)
string0 = ClassUtils.getShortClassName("org.apache.commons.lang.ClassUtils")

# Test 16
# --- translated method: test16 ---
string0 = ClassUtils.getShortClassName("Z")
string1 = ClassUtils.getShortClassName(JObject("Z", JClass("java.lang.Object")), "~3GxJZ")

# Test 2
# --- translated method: test2 ---
string0 = ClassUtils.getShortClassName("B%")

# Test 8018
# --- translated method: test8018 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), "org.apache.commons.lang.builder.ToStringStyle$SimpleToStringStyle")
string1 = ClassUtils.getShortCanonicalName("org.apache.commons.lang.builder.ToStringStyle$SimpleToStringStyle")
string2 = ClassUtils.getPackageName("Class")
string3 = ClassUtils.getShortClassName(class0)

# Test 7654
# --- translated method: test7654 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), "org.apache.commons.lang.builder.ToStringStyle$SimpleToStringStyle")
string1 = ClassUtils.getShortCanonicalName("org.apache.commons.lang.builder.ToStringStyle$SimpleToStringStyle")
string2 = ClassUtils.getPackageName("Class")
string3 = ClassUtils.getShortClassName(class0)

# Test 1130
# --- translated method: test1130 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
class2 = JClass("java.lang.String")
boolean0 = ClassUtils.isAssignable(class1, class2, True)
string1 = ClassUtils.getPackageName("java.lang")
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 6)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class1
classArray0[3] = class1
classArray0[4] = class1
classArray0[5] = class0
boolean1 = ClassUtils.isAssignable(classArray0, classArray0)
string2 = ClassUtils.getPackageName(JObject("java.lang", JClass("java.lang.Object")), "9>g8$A>Z@z|+b(")
string3 = ClassUtils.getShortClassName("9>g8$A>Z@z|+b(")
string4 = ClassUtils.getPackageName("9>g8.A>Z@z|+b(")
object0 = Object()
string5 = ClassUtils.getPackageCanonicalName(object0, "9>g8.A>Z@z|+b(")
boolean2 = ClassUtils.isAssignable(class0, class0)
class3 = JClass("java.lang.String")
string6 = ClassUtils.getShortClassName(class3)

# Test 40
# --- translated method: test40_dup1 ---
classUtils0 = ClassUtils()
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
class2 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class2)
string1 = ClassUtils.getShortClassName(class0)

# Test 28
# --- translated method: test28_dup1 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageCanonicalName(class0)
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 5)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class0
classArray0[3] = class0
classArray0[4] = class0
Class<?>[] classArray1 = ClassUtils.primitivesToWrappers(classArray0)
string1 = ClassUtils.getShortCanonicalName(JObject(class0, JClass("java.lang.Object")), "int")
boolean0 = ClassUtils.isAssignable(class0, class0)
string2 = ClassUtils.getPackageCanonicalName("int")
object0 = Object()
string3 = ClassUtils.getShortClassName(object0, "java.lang")

# Test 10
# --- translated method: test10_dup2 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getShortClassName(class0)

# Test 1676
# --- translated method: test1676 ---
classUtils0 = ClassUtils()
class0 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class0, True)
string0 = ClassUtils.getShortClassName("[$")

# Test 742
# --- translated method: test742 ---
classUtils0 = ClassUtils()
class0 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class0, True)
string0 = ClassUtils.getShortClassName("$")

# Test 88
# --- translated method: test88 ---
string0 = ClassUtils.getShortClassName("?m)P7B$k~")

# Test 8420
# --- translated method: test8420 ---
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader1 = classLoader0.getParent()
classLoader0.setClassAssertionStatus(JObject(None, JClass("java.lang.String")), False)
classLoader2 = classLoader1.getParent()
Class<?> class0 = ClassUtils.getClass(classLoader1, "int")
string0 = ClassUtils.getShortCanonicalName(class0)
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 5)
class1 = JClass("java.lang.Object")
classArray0[0] = class1
class2 = JClass("java.lang.Object")
classArray0[1] = class2
class3 = JClass("java.lang.Object")
classArray0[2] = class3
class4 = JClass("java.lang.Object")
classArray0[3] = class4
class5 = JClass("java.lang.Object")
classArray0[4] = class5
boolean0 = ClassUtils.isAssignable(classArray0, classArray0)
string1 = ClassUtils.getPackageName("int")
class6 = JClass("java.lang.Object")
Class<?> class7 = ClassUtils.wrapperToPrimitive(class6)
Class<?>[] classArray1 = ClassUtils.primitivesToWrappers(classArray0)
Class<?> class8 = ClassUtils.getClass("int")
string2 = ClassUtils.getPackageName(class1)
string3 = ClassUtils.getPackageCanonicalName("G,y[]")
object0 = Object()
string4 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "")

# Test 8238
# --- translated method: test8238 ---
string0 = ClassUtils.getShortClassName("")

# Test 90
# --- translated method: test90 ---
class0 = JClass("java.lang.Object")
boolean0 = ClassUtils.isInnerClass(class0)
string0 = ClassUtils.getPackageName("9'^*|(4")
string1 = ClassUtils.getShortClassName(class0)

# Test 8
# --- translated method: test8 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
string0 = ClassUtils.getPackageCanonicalName(class0)
class1 = JClass("org.apache.commons.lang.ClassUtils")
string1 = ClassUtils.getShortClassName(class1)

# Test 6752
# --- translated method: test6752 ---
string0 = ClassUtils.getShortClassName("")
string1 = ClassUtils.getShortClassName(JObject("", JClass("java.lang.Object")), "J")

# Test 6734
# --- translated method: test6734 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
object0 = Object()
string1 = ClassUtils.getPackageName("Class")
string2 = ClassUtils.getShortClassName("")

# Test 1496
# --- translated method: test1496 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
List<Class<?>> list0 = ClassUtils.getAllSuperclasses((Class<?>) None)
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
object0 = Object()
string1 = ClassUtils.getPackageName(object0, "Class")
string2 = ClassUtils.getPackageName((Class<?>) None)
Class<?> class2 = ClassUtils.wrapperToPrimitive((Class<?>) None)
string3 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "d&2y'sTu%X1:1z,.3")
string4 = ClassUtils.getShortCanonicalName("Class")
class3 = JClass("org.apache.commons.lang.ClassUtils")
string5 = ClassUtils.getPackageName(class3)
boolean0 = ClassUtils.isInnerClass(class0)
string6 = ClassUtils.getPackageName(JObject(None, JClass("java.lang.String")))
classLoader0 = ClassLoader.getSystemClassLoader()
classLoader0.setDefaultAssertionStatus(False)
string7 = ClassUtils.getShortClassName(class3)

# Test 910
# --- translated method: test910 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageCanonicalName("+^%m&.:E$4y:o],ja")
object0 = Object()
object1 = Object()
string1 = ClassUtils.getPackageCanonicalName(object1, "+^%m&.:E$4y:o],ja")
string2 = ClassUtils.getShortClassName("")

# Test 12
# --- translated method: test12 ---
object0 = Object()
string0 = ClassUtils.getPackageCanonicalName(object0, "long")
string1 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.String")))
class0 = JClass("org.apache.commons.lang.ClassUtils")
string2 = ClassUtils.getPackageCanonicalName(class0)
string3 = ClassUtils.getShortClassName("zs")

# Test 2
# --- translated method: test2_dup1 ---
class0 = JClass("java.lang.Object")
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class1)
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))

# Test 8691
# --- translated method: test8691 ---
string0 = ClassUtils.getPackageName("D4%")
string1 = ClassUtils.getPackageName("")
string2 = ClassUtils.getShortClassName("D4%")

# Test 8338
# --- translated method: test8338 ---
string0 = ClassUtils.getPackageCanonicalName("84%")
string1 = ClassUtils.getShortCanonicalName("")
classLoader0 = ClassLoader.getSystemClassLoader()
string2 = ClassUtils.getShortClassName("org.apache.commons.lang.builder.ToStringStyle$SmortPrefixToStringStyle")
class0 = JClass("java.lang.Object")
string3 = ClassUtils.getPackageCanonicalName(class0)
string4 = ClassUtils.getShortClassName(JObject("", JClass("java.lang.Object")), "")

# Test 6001
# --- translated method: test6001 ---
string0 = ClassUtils.getPackageCanonicalName("84%")
string1 = ClassUtils.getShortCanonicalName("")
classLoader0 = ClassLoader.getSystemClassLoader()
string2 = ClassUtils.getShortClassName("org.apache.commons.lang.builder.ToStringStyle$SmortPrefixToStringStyle")
class0 = JClass("java.lang.Object")
string3 = ClassUtils.getPackageCanonicalName(class0)
string4 = ClassUtils.getShortClassName(JObject("", JClass("java.lang.Object")), "")

# Test 1248
# --- translated method: test1248 ---
classUtils0 = ClassUtils()
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isAssignable(class0, class0, True)
class1 = JClass("java.lang.Object")
boolean1 = ClassUtils.isAssignable(class0, class1, False)
string0 = ClassUtils.getShortClassName_orig(classUtils0, JObject(None, JClass("java.lang.String")))
string1 = ClassUtils.getPackageName(JObject("BM.T&EGP:/", JClass("java.lang.Object")), ".")
string2 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.String")))

# Test 169
# --- translated method: test169 ---
class0 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class0, True)
class1 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class1)
boolean1 = ClassUtils.isInnerClass(class1)
string0 = ClassUtils.getShortCanonicalName(class1)
string1 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "aG")

# Test 46
# --- translated method: test46_dup1 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
Class<?>[] classArray0 = ClassUtils.toClass(objectArray0)
class0 = JClass("org.apache.commons.lang.ClassUtils")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
Class<?> class2 = ClassUtils.wrapperToPrimitive(class0)
string0 = ClassUtils.getShortClassName((Class<?>) None)

# Test 34
# --- translated method: test34_dup1 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
string0 = ClassUtils.getShortCanonicalName("")
string1 = ClassUtils.getShortClassName(class0)

# Test 30
# --- translated method: test30 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class0)
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class0, class1)
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 3)
classArray0[0] = class0
classArray0[1] = class0
classArray0[2] = class0
boolean1 = ClassUtils.isAssignable(classArray0, classArray0, True)
Class<?>[] classArray1 = ClassUtils.wrappersToPrimitives(classArray0)
class2 = JClass("java.lang.Object")
List<Class<?>> list1 = ClassUtils.getAllInterfaces(class2)
linkedList0 = LinkedList()
string1 = "Y"
boolean2 = linkedList0.removeLastOccurrence("java.lang")
boolean3 = linkedList0.add("Y")
boolean4 = linkedList0.add("java.lang")
linkedList0.sort((Comparator<? super String>) None)
List<Class<?>> list2 = ClassUtils.convertClassNamesToClasses(linkedList0)
string2 = ClassUtils.getShortClassName(JObject(class1, JClass("java.lang.Object")), "java.lang")

# Test 26
# --- translated method: test26_dup3 ---
string0 = "Array element "
string1 = ClassUtils.getPackageName("Array element ")
classUtils0 = ClassUtils()
class0 = JClass("java.lang.Object")
string2 = ClassUtils.getShortClassName(class0)

# Test 7629
# --- translated method: test7629 ---
string0 = ClassUtils.getShortClassName(JObject(", JClass("java.lang.Object"));", ";")
string1 = ClassUtils.getPackageCanonicalName(";")
string2 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.String")))
string3 = ClassUtils.getShortClassName("!$")
class0 = JClass("java.lang.String")
string4 = ClassUtils.getShortClassName(class0)

# Test 7762
# --- translated method: test7762 ---
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortClassName(JObject("5.1", JClass("java.lang.Object")), "byte")
string1 = ClassUtils.getPackageCanonicalName("5.1")
string2 = ClassUtils.getPackageCanonicalName(".")
string3 = ClassUtils.getShortClassName("")
class0 = JClass("java.lang.Object")
string4 = ClassUtils.getShortClassName(class0)
string5 = ClassUtils.getShortClassName_orig(classUtils0, ".")
string6 = ClassUtils.getPackageName(JObject("", JClass("java.lang.Object")), JObject(None, JClass("java.lang.String")))
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class0)
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject("String", JClass("java.lang.Object"))
objectArray0[1] = JObject("5", JClass("java.lang.Object"))
objectArray0[2] = JObject("byte", JClass("java.lang.Object"))
objectArray0[3] = JObject("5.1", JClass("java.lang.Object"))
objectArray0[4] = JObject("String", JClass("java.lang.Object"))
Class<?>[] classArray0 = ClassUtils.toClass(objectArray0)
string7 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "[java.lang.String")

# Test 4416
# --- translated method: test4416 ---
string0 = ClassUtils.getShortClassName(JObject("j1W\"oIYc", JClass("java.lang.Object")), "org.apache.commons.lang.builder.ToStringStyle$1")
string1 = ClassUtils.getShortClassName("org.apache.commons.lang.builder.ToStringStyle$1")

# Test 4250
# --- translated method: test4250 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
string0 = ClassUtils.getShortClassName((Class<?>) None)

# Test 1136
# --- translated method: test1136 ---
classUtils0 = ClassUtils()
classUtils1 = ClassUtils()
class0 = JClass("java.lang.String")
boolean0 = ClassUtils.isInnerClass(class0)
string0 = ClassUtils.getShortClassName("$")

# Test 32
# --- translated method: test32_dup1 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isInnerClass(class0)
class1 = JClass("java.lang.Object")
string0 = ClassUtils.getPackageName(class1)
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject(class0, JClass("java.lang.Object"))
Class<?>[] classArray0 = ClassUtils.toClass(objectArray0)
string1 = ClassUtils.getShortCanonicalName("byte")
string2 = ClassUtils.getShortClassName_orig("line.separator", "c7]yyK_")
Class<?>[] classArray1 = ClassUtils.toClass(classArray0)
string3 = ClassUtils.getPackageName("byte")
string4 = ClassUtils.getShortCanonicalName(class0)
object0 = Object()
string5 = ClassUtils.getShortClassName(object0, "ClassUtils")
class2 = JClass("java.lang.Object")
Class<?> class3 = ClassUtils.primitiveToWrapper(class2)
boolean1 = ClassUtils.isAssignable(classArray0, classArray0)
string6 = ClassUtils.getPackageName(JObject(class0, JClass("java.lang.Object")), "byte")
boolean2 = ClassUtils.isAssignable(class2, class0, True)
List<Class<?>> list0 = ClassUtils.getAllSuperclasses(class1)
Class<?>[] classArray2 = ClassUtils.toClass(classArray0)
string7 = ClassUtils.getShortClassName(JObject("byte", JClass("java.lang.Object")), "line.separator")

# Test 12
# --- translated method: test12_dup1 ---
class0 = JClass("java.lang.Object")
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
class1 = JClass("java.lang.Object")
Class<?> class2 = ClassUtils.primitiveToWrapper(class1)
class3 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isInnerClass(class3)
string0 = ClassUtils.getPackageName(JObject(list0, JClass("java.lang.Object")), "<None>")
string1 = ClassUtils.getShortCanonicalName(JObject(list0, JClass("java.lang.Object")), "")
string2 = ClassUtils.getShortClassName("<None>")

# Test 8
# --- translated method: test8_dup1 ---
object0 = Object()
string0 = ClassUtils.getShortClassName(object0, "21!2wHK.0G5E^nE")

# Test 4
# --- translated method: test4 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getShortClassName(class0)
List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0)
class1 = JClass("java.lang.Object")
boolean0 = ClassUtils.isAssignable(class1, class0, True)
string1 = ClassUtils.getShortClassName("z5YQZh!n{")

# Test 2
# --- translated method: test2 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isAssignable(class0, class0, False)
string0 = ClassUtils.getShortClassName("short")

# Test 2
# --- translated method: test2_dup2 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isAssignable(class0, class0, False)
string0 = ClassUtils.getShortClassName("short")

# Test 6996
# --- translated method: test6996 ---
classUtils0 = ClassUtils()
string0 = ClassUtils.getShortCanonicalName("$")
string1 = ClassUtils.getShortClassName("~N$RN9kunrWg7p8")

# Test 1208
# --- translated method: test1208 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 2)
string0 = ClassUtils.getPackageName("L")
string1 = ClassUtils.getShortClassName("sRb")

# Test 5054
# --- translated method: test5054 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 2)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, "path.separator")
class2 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageCanonicalName(class2)
string2 = ClassUtils.getShortClassName("Object")

# Test 5898
# --- translated method: test5898 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 2)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, "path.separator")
class2 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageCanonicalName("Object")
string2 = ClassUtils.getShortClassName("Object")

# Test 6186
# --- translated method: test6186 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 2)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, "path.separator")
class2 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageCanonicalName(class2)
string2 = ClassUtils.getShortClassName("Object")

# Test 510
# --- translated method: test510 ---
string0 = ClassUtils.getShortCanonicalName("I?JFloat(5)?B")
class0 = JClass("java.lang.Object")
string1 = ClassUtils.getShortCanonicalName(class0)
string2 = ClassUtils.getShortClassName(JObject(None, JClass("java.lang.Object")), "I?JFloat(5)?B")
boolean0 = ClassUtils.isAssignable((Class<?>[]) None, (Class<?>[]) None, False)
class1 = JClass("java.lang.Object")
string3 = ClassUtils.getShortClassName(class1)

# Test 26
# --- translated method: test26_dup4 ---
classArray0 = (Class<Object>[]) Array.newInstance(JClass("Class"), 2)
class0 = JClass("java.lang.Object")
classArray0[0] = class0
class1 = JClass("java.lang.Object")
classArray0[1] = class1
boolean0 = ClassUtils.isAssignable(classArray0, classArray0, True)
object0 = Object()
string0 = ClassUtils.getShortClassName_orig(object0, "path.separator")
class2 = JClass("java.lang.Object")
string1 = ClassUtils.getPackageCanonicalName(class2)
string2 = ClassUtils.getShortClassName("Object")

# Test 24
# --- translated method: test24_dup1 ---
class0 = JClass("org.apache.commons.lang.ClassUtils")
boolean0 = ClassUtils.isAssignable(class0, class0, False)
string0 = ""
string1 = ClassUtils.getPackageName(JObject(class0, JClass("java.lang.Object")), "")
object0 = Object()
string2 = ClassUtils.getShortClassName(object0, JObject(None, JClass("java.lang.String")))

# Test 6
# --- translated method: test6 ---
class0 = JClass("java.lang.Object")
string0 = ClassUtils.getShortClassName(class0)

# Test 4
# --- translated method: test4_dup1 ---
class0 = JClass("java.lang.Object")
Class<?> class1 = ClassUtils.wrapperToPrimitive(class0)
boolean0 = ClassUtils.isAssignable(class0, (Class<?>) None, True)
string0 = ClassUtils.getShortClassName(JObject(class0, JClass("java.lang.Object")), "Can't find a public method for ")
