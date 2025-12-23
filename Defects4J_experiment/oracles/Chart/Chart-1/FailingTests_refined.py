
import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Chart-1b-bundle"
JVM11  = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

# Locate the mis-placed helper jar (one level above jpype/__init__.py)
pkg_dir   = os.path.dirname(jpype.__file__)                      # ...\site-packages\jpype
site_pkgs = os.path.dirname(pkg_dir)                             # ...\site-packages
helper_jar = os.path.join(site_pkgs, "org.jpype.jar")
assert os.path.exists(helper_jar), f"Missing helper jar at {helper_jar}"

# Build classpath: bundle classes + all libs + helper jar
cp = [os.path.join(BUNDLE, "classes")] + glob.glob(os.path.join(BUNDLE, "lib", "*.jar"))
cp.append(helper_jar)
classpath = os.pathsep.join(cp)

# Start the JVM (pass JDK 11 explicitly)
if not jpype.isJVMStarted():
    jpype.startJVM(
        JVM11,
        "-ea",
        "-Duser.timezone=America/Los_Angeles",
        classpath=classpath,
        convertStrings=True,
    )


# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================

# ==============================================================================

# === injected: results collector (lightweight) ======================
# This header is safe to duplicate; guards avoid redefinition.
if "__JPYPE_REFINED_COLLECTOR__" not in globals():
    __JPYPE_REFINED_COLLECTOR__ = True
    try:
        import os
        import pandas as _pd  # pandas is used if available
    except Exception:
        _pd = None

    if "RESULT_ROWS" not in globals():
        RESULT_ROWS = []  # list of dicts: {"test": ..., "expected": ..., "actual": ...}

    def __record_result__(test_id: str, expected: str, actual):
        # Keep string form of actual so Java objects won't break Excel serialization
        try:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": str(actual)})
        except Exception as _e:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": f"__record_error__: {_e}"})
        # Refresh Excel on every record; safe if file is run block-by-block
        try:
            if _pd is not None:
                _xlsx = os.path.splitext(__file__)[0] + "_results.xlsx"
                _pd.DataFrame(RESULT_ROWS).to_excel(_xlsx, index=False)
        except Exception:
            # Silently ignore if writing fails mid-run; later records will retry.
            pass
# ===================================================================
# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from java.awt import Point
from java.awt import SystemColor
from java.util import ArrayDeque
from java.util import Date
from java.util import Locale
from java.util import TimeZone
from java.util import Vector
from org.jfree.chart import JFreeChart
from org.jfree.chart import LegendItemCollection
from org.jfree.chart.axis import CategoryAxis
from org.jfree.chart.axis import CategoryAxis3D
from org.jfree.chart.axis import CyclicNumberAxis
from org.jfree.chart.axis import DateAxis
from org.jfree.chart.axis import LogAxis
from org.jfree.chart.axis import LogarithmicAxis
from org.jfree.chart.axis import ModuloAxis
from org.jfree.chart.axis import NumberAxis
from org.jfree.chart.axis import PeriodAxis
from org.jfree.chart.labels import StandardCategorySeriesLabelGenerator
from org.jfree.chart.plot import CategoryPlot
from org.jfree.chart.plot import CombinedDomainCategoryPlot
from org.jfree.chart.plot import CombinedRangeCategoryPlot
from org.jfree.chart.plot import MeterPlot
from org.jfree.chart.plot import MultiplePiePlot
from org.jfree.chart.plot import WaferMapPlot
from org.jfree.chart.renderer.category import BarRenderer
from org.jfree.chart.renderer.category import BoxAndWhiskerRenderer
from org.jfree.chart.renderer.category import DefaultCategoryItemRenderer
from org.jfree.chart.renderer.category import GanttRenderer
from org.jfree.chart.renderer.category import GroupedStackedBarRenderer
from org.jfree.chart.renderer.category import LayeredBarRenderer
from org.jfree.chart.renderer.category import LevelRenderer
from org.jfree.chart.renderer.category import LineRenderer3D
from org.jfree.chart.renderer.category import MinMaxCategoryRenderer
from org.jfree.chart.renderer.category import ScatterRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer3D
from org.jfree.chart.renderer.category import StatisticalBarRenderer
from org.jfree.chart.renderer.category import StatisticalLineAndShapeRenderer
from org.jfree.chart.renderer.xy import XYBoxAndWhiskerRenderer
from org.jfree.chart.urls import StandardCategoryURLGenerator
from org.jfree.chart.util import Layer
from org.jfree.data import Range
from org.jfree.data.general import DefaultValueDataset
from org.jfree.data.jdbc import JDBCXYDataset
from org.jfree.data.statistics import DefaultMultiValueCategoryDataset
from org.jfree.data.statistics import DefaultStatisticalCategoryDataset
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Quarter
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.chart.axis import CategoryAxis
from org.jfree.chart.axis import SubCategoryAxis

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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 25279
# --- translated method: test25279 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte(17)
byteArray0[1] = JByte(0)
byteArray0[3] = JByte((-55))
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "4^3")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("4^3")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25279', 'FAILING', result)

# Test 25272
# --- translated method: test25272 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25272', 'FAILING', result)

# Test 25269
# --- translated method: test25269 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, JObject(standardCategoryURLGenerator0, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25269', 'FAILING', result)

# Test 25230
# --- translated method: test25230 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
statisticalLineAndShapeRenderer0.clearSeriesStrokes(True)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems()
ganttRenderer0 = GanttRenderer()
boolean2 = ganttRenderer0.hasListener(categoryPlot0)
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25230', 'FAILING', result)

# Test 25227
# --- translated method: test25227 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.valueToString((-1806.3111910271764))
string1 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
cyclicNumberAxis0.setTickMarkOutsideLength(JFloat(0.0))
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
systemColor0 = SystemColor.text
ganttRenderer0.setShadowPaint(systemColor0)
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25227', 'FAILING', result)

# Test 25101
# --- translated method: test25101 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryURLGenerator0 = statisticalBarRenderer0.getBaseURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator1 = statisticalBarRenderer0.getSeriesURLGenerator((-1303))
statisticalBarRenderer1.setSeriesURLGenerator(5, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(3.0, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Null 'orientation' argument.")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
millisecond0 = Millisecond()
periodAxis0 = PeriodAxis(JObject(None, JClass("java.lang.String")), millisecond0, millisecond0)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, periodAxis0, statisticalBarRenderer0)
categoryAxis3D0 = CategoryAxis3D()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis3D0, periodAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25101', 'FAILING', result)

# Test 24970
# --- translated method: test24970 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer1.getSeriesURLGenerator(4)
statisticalBarRenderer1.setSeriesURLGenerator(3, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(1.0, "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("4+(9GVDlp~b7pXP,Lpq")
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_ADVANCE_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection2 = statisticalBarRenderer2.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setAutoPopulateSeriesFillPaint(False)
ganttRenderer0.setCompletePaint(statisticalBarRenderer2.DEFAULT_VALUE_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24970', 'FAILING', result)

# Test 24939
# --- translated method: test24939 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
boolean2 = numberTickUnit0.equals(JObject(None, JClass("java.lang.Object")))
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
ganttRenderer0.setEndPercent(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24939', 'FAILING', result)

# Test 24936
# --- translated method: test24936 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
xYBoxAndWhiskerRenderer0 = XYBoxAndWhiskerRenderer()
boolean2 = categoryAxis0.hasListener(xYBoxAndWhiskerRenderer0)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24936', 'FAILING', result)

# Test 24921
# --- translated method: test24921 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24921', 'FAILING', result)

# Test 24886
# --- translated method: test24886 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
byteArray0 = JArray(JByte)(4)
byteArray0[0] = JByte(17)
byteArray0[1] = JByte(0)
byteArray0[2] = JByte((-36))
byteArray0[3] = JByte((-55))
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24886', 'FAILING', result)

# Test 24875
# --- translated method: test24875 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, JObject(standardCategoryURLGenerator0, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer1 = GanttRenderer()
ganttRenderer1.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24875', 'FAILING', result)

# Test 24853
# --- translated method: test24853 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24853', 'FAILING', result)

# Test 24784
# --- translated method: test24784 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
BarRenderer.setDefaultShadowsVisible(False)
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
statisticalBarRenderer1.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer1.ZERO), "Y.U~")
statisticalLineAndShapeRenderer0.setSeriesLinesVisible(500, False)
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("defects4j.instrumentation.enabled")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer2)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24784', 'FAILING', result)

# Test 24693
# --- translated method: test24693 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(694)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24693', 'FAILING', result)

# Test 24564
# --- translated method: test24564 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24564', 'FAILING', result)

# Test 24540
# --- translated method: test24540 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.valueToString((-1806.3111910271764))
string1 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24540', 'FAILING', result)

# Test 24511
# --- translated method: test24511 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), False)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24511', 'FAILING', result)

# Test 24408
# --- translated method: test24408 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(264)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(264, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24408', 'FAILING', result)

# Test 24372
# --- translated method: test24372 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24372', 'FAILING', result)

# Test 24324
# --- translated method: test24324 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24324', 'FAILING', result)

# Test 24197
# --- translated method: test24197 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24197', 'FAILING', result)

# Test 24129
# --- translated method: test24129 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24129', 'FAILING', result)

# Test 24081
# --- translated method: test24081 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24081', 'FAILING', result)

# Test 17725
# --- translated method: test17725 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalLineAndShapeRenderer0.ZERO), "R/6Ft")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test17725', 'FAILING', result)

# Test 21125
# --- translated method: test21125 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalLineAndShapeRenderer0.ZERO), "WPn@@")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test21125', 'FAILING', result)

# Test 21949
# --- translated method: test21949 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test21949', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 3954
# --- translated method: test3954 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3954', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 3954
# --- translated method: test3954 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3954', 'FAILING', result)

# Test 3
# --- translated method: test3_dup1 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 3
# --- translated method: test3_dup2 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 3
# --- translated method: test3_dup3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 57933
# --- translated method: test57933 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test57933', 'FAILING', result)

# Test 3
# --- translated method: test3_dup4 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 2872
# --- translated method: test2872 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("Null 'paint' argument.")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2872', 'FAILING', result)

# Test 2856
# --- translated method: test2856 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE)
lineRenderer3D0.setXOffset(0.2)
scatterRenderer0 = ScatterRenderer()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2856', 'FAILING', result)

# Test 2838
# --- translated method: test2838 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis1 = LogarithmicAxis("N5]R:bXhkjMQ?_t")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis1)
combinedRangeCategoryPlot0.zoom(0.2)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2838', 'FAILING', result)

# Test 2825
# --- translated method: test2825 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
stringArray0[7] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2825', 'FAILING', result)

# Test 2824
# --- translated method: test2824 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
logarithmicAxis1.setRangeWithMargins(0.0, 1.0E-100)
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
stringArray0[7] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2824', 'FAILING', result)

# Test 2810
# --- translated method: test2810 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2810', 'FAILING', result)

# Test 2797
# --- translated method: test2797 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
cyclicNumberAxis0 = CyclicNumberAxis(4877.470678, 0.0, "+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2797', 'FAILING', result)

# Test 2795
# --- translated method: test2795 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
logarithmicAxis1 = LogarithmicAxis("")
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2795', 'FAILING', result)

# Test 2728
# --- translated method: test2728 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2728', 'FAILING', result)

# Test 2709
# --- translated method: test2709 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(2.302585092994046)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2709', 'FAILING', result)

# Test 2693
# --- translated method: test2693 ---
levelRenderer0 = LevelRenderer()
levelRenderer0.setAutoPopulateSeriesStroke(False)
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setItemMargin(340.0)
cyclicNumberAxis0 = CyclicNumberAxis(1.0E-8)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2693', 'FAILING', result)

# Test 2650
# --- translated method: test2650 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
logarithmicAxis1 = LogarithmicAxis(JObject(None, JClass("java.lang.String")))
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2650', 'FAILING', result)

# Test 2625
# --- translated method: test2625 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
jDBCXYDataset0 = JDBCXYDataset(JObject(None, JClass("java.sql.Connection")))
range0 = jDBCXYDataset0.getRangeBounds(True)
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2625', 'FAILING', result)

# Test 2542
# --- translated method: test2542 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("Null 'generator' argument.")
logAxis0 = LogAxis()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logAxis0)
combinedRangeCategoryPlot0.zoom((-1825.5))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2542', 'FAILING', result)

# Test 2528
# --- translated method: test2528 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom((-115.95))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2528', 'FAILING', result)

# Test 2492
# --- translated method: test2492 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE)
lineRenderer3D0.setXOffset(0.2)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2492', 'FAILING', result)

# Test 2472
# --- translated method: test2472 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
stroke0 = combinedRangeCategoryPlot0.getOutlineStroke()
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2472', 'FAILING', result)

# Test 2450
# --- translated method: test2450 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2450', 'FAILING', result)

# Test 2452
# --- translated method: test2452 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
defaultValueDataset0 = DefaultValueDataset(JDouble(levelRenderer0.ZERO))
meterPlot0 = MeterPlot(defaultValueDataset0)
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(meterPlot0.DEFAULT_OUTLINE_PAINT)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2452', 'FAILING', result)

# Test 2371
# --- translated method: test2371 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setItemMargin(340.0)
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setBaseShapesFilled(False)
statisticalLineAndShapeRenderer1 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer1.setUseSeriesOffset(True)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2371', 'FAILING', result)

# Test 2280
# --- translated method: test2280 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
logarithmicAxis1 = LogarithmicAxis("")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(500)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2280', 'FAILING', result)

# Test 2267
# --- translated method: test2267 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
logarithmicAxis1 = LogarithmicAxis("]|y/D+k8^")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis1)
combinedRangeCategoryPlot0.zoom(JFloat(2.0))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2267', 'FAILING', result)

# Test 2266
# --- translated method: test2266 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
cyclicNumberAxis0 = CyclicNumberAxis(4877.470678, 0.0, "+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
combinedRangeCategoryPlot0.zoom(0.05)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2266', 'FAILING', result)

# Test 2253
# --- translated method: test2253 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(255.0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2253', 'FAILING', result)

# Test 2071
# --- translated method: test2071 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2071', 'FAILING', result)

# Test 1946
# --- translated method: test1946 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test1946', 'FAILING', result)

# Test 1903
# --- translated method: test1903 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test1903', 'FAILING', result)

# Test 1900
# --- translated method: test1900 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(JFloat(0.0))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test1900', 'FAILING', result)

# Test 541
# --- translated method: test541 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test541', 'FAILING', result)

# Test 2710
# --- translated method: test2710 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(2.302585092994046)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test2710', 'FAILING', result)

# Test 3419
# --- translated method: test3419 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(JObject(None, JClass("org.jfree.chart.axis.ValueAxis")))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3419', 'FAILING', result)

# Test 3505
# --- translated method: test3505 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3505', 'FAILING', result)

# Test 3
# --- translated method: test3_dup5 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 3
# --- translated method: test3_dup6 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test3', 'FAILING', result)

# Test 119419
# --- translated method: test119419 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
boxAndWhiskerRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(boxAndWhiskerRenderer0, )
__record_result__('test119419', 'FAILING', result)

# Test 11841
# --- translated method: test11841 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
categoryPlot0 = CategoryPlot()
boxAndWhiskerRenderer0.setPlot(categoryPlot0)
boxAndWhiskerRenderer1 = BoxAndWhiskerRenderer()
legendItemCollection0 = boxAndWhiskerRenderer1.getLegendItems()
legendItemCollection1 = boxAndWhiskerRenderer1.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(boxAndWhiskerRenderer0, )
__record_result__('test11841', 'FAILING', result)

# Test 27207
# --- translated method: test27207 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
vector0 = Vector()
arrayDeque0 = ArrayDeque()
categoryPlot0.setRangeMinorGridlinePaint(boxAndWhiskerRenderer0.DEFAULT_VALUE_LABEL_PAINT)
boolean1 = arrayDeque0.add(locale0)
locale1 = Locale.lookup(vector0, arrayDeque0)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
lineRenderer3D0 = LineRenderer3D()
multiplePiePlot0 = MultiplePiePlot()
dateAxis0 = DateAxis("{0}", timeZone0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62)
legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test27207', 'FAILING', result)

# Test 26884
# --- translated method: test26884 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.KOREA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryPlot1 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0)
jFreeChart0 = JFreeChart("/@Bed=5C", categoryPlot0)
categoryPlot2 = jFreeChart0.getCategoryPlot()
groupedStackedBarRenderer0.setPlot(categoryPlot2)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349))
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
categoryPlot3 = CategoryPlot()
drawingSupplier0 = categoryPlot1.getDrawingSupplier()
categoryPlot3.setDrawingSupplier(drawingSupplier0)
groupedStackedBarRenderer0.setPlot(categoryPlot3)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test26884', 'FAILING', result)

# Test 24970
# --- translated method: test24970_dup1 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryPlot1 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0)
jFreeChart0 = JFreeChart("/@Bed=5C", categoryPlot0)
categoryPlot2 = jFreeChart0.getCategoryPlot()
groupedStackedBarRenderer0.setPlot(categoryPlot2)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349))
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
categoryPlot3 = CategoryPlot()
drawingSupplier0 = categoryPlot1.getDrawingSupplier()
categoryPlot3.setDrawingSupplier(drawingSupplier0)
groupedStackedBarRenderer0.setPlot(categoryPlot3)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test24970', 'FAILING', result)

# Test 25961
# --- translated method: test25961 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
vector0 = Vector()
arrayDeque0 = ArrayDeque()
boolean1 = arrayDeque0.add(locale0)
locale1 = Locale.lookup(vector0, arrayDeque0)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
lineRenderer3D0 = LineRenderer3D()
multiplePiePlot0 = MultiplePiePlot()
dateAxis0 = DateAxis("{0}", timeZone0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62)
legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test25961', 'FAILING', result)

# Test 16168
# --- translated method: test16168 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test16168', 'FAILING', result)

# Test 22958
# --- translated method: test22958 ---
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test22958', 'FAILING', result)

# Test 3284
# --- translated method: test3284 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
basicStroke0 = JObject(WaferMapPlot.DEFAULT_CROSSHAIR_STROKE, JClass("java.awt.BasicStroke"))
minMaxCategoryRenderer0.setGroupStroke(basicStroke0)
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test3284', 'FAILING', result)

# Test 28453
# --- translated method: test28453 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test28453', 'FAILING', result)

# Test 15888
# --- translated method: test15888 ---
statisticalBarRenderer0 = StatisticalBarRenderer()
lineRenderer3D0 = LineRenderer3D()
subCategoryAxis0 = SubCategoryAxis("N!T[wr~UuG( };{>4fA")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test15888', 'FAILING', result)

# Test 15814
# --- translated method: test15814 ---
layeredBarRenderer0 = LayeredBarRenderer()
layeredBarRenderer0.setSeriesBarWidth(0, 292.5277)
subCategoryAxis0 = SubCategoryAxis("")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
lineRenderer3D0 = LineRenderer3D()
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test15814', 'FAILING', result)

# Test 15239
# --- translated method: test15239 ---
layeredBarRenderer0 = LayeredBarRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
lineRenderer3D0 = LineRenderer3D()
subCategoryAxis0 = SubCategoryAxis("N!T[wr~UuG( };{>4fA")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test15239', 'FAILING', result)

# Test 44070
# --- translated method: test44070 ---
lineRenderer3D0 = LineRenderer3D()
categoryPlot0 = CategoryPlot()
lineRenderer3D0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test44070', 'FAILING', result)

# Test 35164
# --- translated method: test35164 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
scatterRenderer0 = ScatterRenderer()
range0 = Range(0.0, JDouble(scatterRenderer0.ZERO))
moduloAxis0 = ModuloAxis("j", range0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(moduloAxis0)
scatterRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(scatterRenderer0, )
__record_result__('test35164', 'FAILING', result)

# Test 12806
# --- translated method: test12806 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer1, )
__record_result__('test12806', 'FAILING', result)

# Test 12625
# --- translated method: test12625 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection1 = LegendItemCollection()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test12625', 'FAILING', result)

# Test 12556
# --- translated method: test12556 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
layer0 = Layer.BACKGROUND
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer1, )
__record_result__('test12556', 'FAILING', result)

# Test 12327
# --- translated method: test12327 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
byteArray0 = JArray(JByte)(9)
byteArray0[0] = JByte(19)
byteArray0[1] = JByte(1)
byteArray0[2] = JByte(32)
byteArray0[3] = JByte((-92))
byteArray0[4] = JByte(100)
byteArray0[5] = JByte((-47))
byteArray0[6] = JByte(23)
byteArray0[7] = JByte(118)
byteArray0[8] = JByte(79)
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test12327', 'FAILING', result)

# Test 12166
# --- translated method: test12166 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer1, )
__record_result__('test12166', 'FAILING', result)

# Test 12454
# --- translated method: test12454 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), statisticalLineAndShapeRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test12454', 'FAILING', result)

# Test 12788
# --- translated method: test12788 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer2 = MinMaxCategoryRenderer()
minMaxCategoryRenderer2.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer2, )
__record_result__('test12788', 'FAILING', result)

# Test 8251
# --- translated method: test8251 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer1.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer1, )
__record_result__('test8251', 'FAILING', result)

# Test 8558
# --- translated method: test8558 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test8558', 'FAILING', result)

# Test 2082
# --- translated method: test2082 ---
statisticalBarRenderer0 = StatisticalBarRenderer()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
objectArray1 = JArray(JClass("java.lang.Object"))(8)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
object0 = defaultCategoryItemRenderer0.clone()
categorySeriesLabelGenerator0 = statisticalBarRenderer0.getLegendItemLabelGenerator()
defaultCategoryItemRenderer0.setLegendItemToolTipGenerator(categorySeriesLabelGenerator0)
cyclicNumberAxis0 = CyclicNumberAxis((-3462.345870784), "{0}")
cyclicNumberAxis0.setLabelPaint((JObject(object0, JClass("org.jfree.chart.renderer.AbstractRenderer"))).DEFAULT_OUTLINE_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0)
defaultCategoryItemRenderer0.setSeriesShapesFilled(1160, False)
objectArray1[0] = object0
objectArray1[1] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[3] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[4] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[5] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[6] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
defaultCategoryItemRenderer0.setAutoPopulateSeriesOutlineStroke(True)
objectArray1[7] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray0[0] = objectArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalBarRenderer0, )
__record_result__('test2082', 'FAILING', result)

# Test 14890
# --- translated method: test14890 ---
statisticalBarRenderer0 = StatisticalBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(statisticalBarRenderer0, )
__record_result__('test14890', 'FAILING', result)

# Test 13944
# --- translated method: test13944 ---
stackedBarRenderer3D0 = StackedBarRenderer3D((-775.0), (-775.0))
categoryAxis3D0 = CategoryAxis3D()
categoryAxis3D0.setTickLabelFont(JObject(stackedBarRenderer3D0.ZERO, JClass("java.lang.Comparable")), stackedBarRenderer3D0.DEFAULT_VALUE_LABEL_FONT)
logAxis0 = LogAxis()
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis3D0, logAxis0, stackedBarRenderer3D0)
paint0 = categoryPlot0.getBackgroundPaint()
stackedBarRenderer3D0.setLegendTextPaint(81, paint0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getLegendItems(stackedBarRenderer3D0, )
__record_result__('test13944', 'FAILING', result)
