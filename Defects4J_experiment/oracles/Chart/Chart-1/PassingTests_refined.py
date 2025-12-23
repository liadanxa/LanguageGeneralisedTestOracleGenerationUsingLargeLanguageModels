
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
from jpype import JClass, JObject
from java.util import Date
from java.util import Locale
from java.util import TimeZone
from org.jfree.chart import JFreeChart
from org.jfree.chart.axis import CategoryAxis3D
from org.jfree.chart.axis import CyclicNumberAxis
from org.jfree.chart.axis import DateAxis
from javax.swing import JProgressBar
from javax.swing.border import AbstractBorder
from javax.swing.border import CompoundBorder
from org.jfree.chart import BufferedImageRenderingSource
from org.jfree.chart.axis import ExtendedCategoryAxis
from org.jfree.chart.axis import PeriodAxis
from org.jfree.chart.labels import StandardCategorySeriesLabelGenerator
from org.jfree.chart.plot import CategoryPlot
from org.jfree.chart.plot import CombinedDomainCategoryPlot
from org.jfree.chart.plot import CombinedRangeCategoryPlot
from org.jfree.chart.plot import DrawingSupplier
from org.jfree.chart.plot import IntervalMarker
from org.jfree.chart.plot import MeterPlot
from org.jfree.chart.plot import MultiplePiePlot
from org.jfree.chart.plot import Plot
from org.jfree.chart.plot import PlotOrientation
from org.jfree.chart.plot import PlotRenderingInfo
from org.jfree.chart.plot import WaferMapPlot
from org.jfree.chart.renderer import AbstractRenderer
from org.jfree.chart.renderer import WaferMapRenderer
from org.jfree.chart.renderer.category import AreaRenderer
from org.jfree.chart.renderer.category import BarRenderer
from org.jfree.chart.renderer.category import BarRenderer3D
from org.jfree.chart.renderer.category import BoxAndWhiskerRenderer
from org.jfree.chart.renderer.category import CategoryItemRendererState
from org.jfree.chart.renderer.category import CategoryStepRenderer
from org.jfree.chart.renderer.category import DefaultCategoryItemRenderer
from org.jfree.chart.renderer.category import GanttRenderer
from org.jfree.chart.renderer.category import GroupedStackedBarRenderer
from org.jfree.chart.renderer.category import IntervalBarRenderer
from org.jfree.chart.renderer.category import LayeredBarRenderer
from org.jfree.chart.renderer.category import LevelRenderer
from org.jfree.chart.renderer.category import LineAndShapeRenderer
from org.jfree.chart.renderer.category import LineRenderer3D
from org.jfree.chart.renderer.category import MinMaxCategoryRenderer
from org.jfree.chart.renderer.category import ScatterRenderer
from org.jfree.chart.renderer.category import StackedAreaRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer3D
from org.jfree.chart.renderer.category import StatisticalBarRenderer
from org.jfree.chart.renderer.category import StatisticalLineAndShapeRenderer
from org.jfree.chart.renderer.category import WaterfallBarRenderer
from org.jfree.chart.renderer.xy import XYBoxAndWhiskerRenderer
from org.jfree.chart.text import TextBlock
from org.jfree.chart.text import TextBox
from org.jfree.chart.urls import CategoryURLGenerator
from org.jfree.chart.urls import StandardCategoryURLGenerator
from org.jfree.chart.util import GradientPaintTransformer
from org.jfree.chart.util import Layer
from org.jfree.chart.util import LengthAdjustmentType
from org.jfree.chart.util import RectangleAnchor
from org.jfree.chart.util import RectangleInsets
from org.jfree.chart.util import StandardGradientPaintTransformer
from org.jfree.data import Range
from org.jfree.data.category import CategoryDataset
from org.jfree.data.category import DefaultCategoryDataset
from org.jfree.data.category import DefaultIntervalCategoryDataset
from org.jfree.data.gantt import TaskSeriesCollection
from org.jfree.data.general import DefaultValueDataset
from org.jfree.data.jdbc import JDBCCategoryDataset
from org.jfree.data.jdbc import JDBCXYDataset
from org.jfree.data.statistics import DefaultMultiValueCategoryDataset
from org.jfree.data.statistics import DefaultStatisticalCategoryDataset
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Quarter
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

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 25299
# --- translated method: test25299 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test25299', 'PASSING', result)

# Test 24889
# --- translated method: test24889 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24889', 'PASSING', result)

# Test 24375
# --- translated method: test24375 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(250)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24375', 'PASSING', result)

# Test 24221
# --- translated method: test24221 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(428)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test24221', 'PASSING', result)

# Test 23022
# --- translated method: test23022 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test23022', 'PASSING', result)

# Test 20192
# --- translated method: test20192 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
result = oracle_getLegendItems(statisticalLineAndShapeRenderer0, )
__record_result__('test20192', 'PASSING', result)

# Test 5783
# --- translated method: test5783 ---
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test5783', 'PASSING', result)

# Test 27233
# --- translated method: test27233 ---
levelRenderer0 = LevelRenderer()
result = oracle_getLegendItems(levelRenderer0, )
__record_result__('test27233', 'PASSING', result)

# Test 12487
# --- translated method: test12487 ---
ganttRenderer0 = GanttRenderer()
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
extendedCategoryAxis0 = ExtendedCategoryAxis("")
cyclicNumberAxis0 = CyclicNumberAxis(0.05, 3.0, "Not implemented.")
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, extendedCategoryAxis0, cyclicNumberAxis0, boxAndWhiskerRenderer0)
result = oracle_getLegendItems(boxAndWhiskerRenderer0, )
__record_result__('test12487', 'PASSING', result)

# Test 21546
# --- translated method: test21546 ---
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
string0 = "E"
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
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test21546', 'PASSING', result)

# Test 20236
# --- translated method: test20236 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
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
result = oracle_getLegendItems(groupedStackedBarRenderer0, )
__record_result__('test20236', 'PASSING', result)

# Test 6320
# --- translated method: test6320 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test6320', 'PASSING', result)

# Test 4257
# --- translated method: test4257 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
int0 = 0
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test4257', 'PASSING', result)

# Test 4160
# --- translated method: test4160 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
int0 = 0
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test4160', 'PASSING', result)

# Test 4157
# --- translated method: test4157 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test4157', 'PASSING', result)

# Test 4104
# --- translated method: test4104 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.clearSeriesPaints(False)
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test4104', 'PASSING', result)

# Test 4042
# --- translated method: test4042 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(False)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(1, 5)
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test4042', 'PASSING', result)

# Test 3974
# --- translated method: test3974 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection1 = lineRenderer3D0.getLegendItems()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test3974', 'PASSING', result)

# Test 3845
# --- translated method: test3845 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(False)
layeredBarRenderer0 = LayeredBarRenderer()
layeredBarRenderer0.setSeriesBarWidth(0, 292.5277)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(1, 5)
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test3845', 'PASSING', result)

# Test 3575
# --- translated method: test3575 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.clearSeriesPaints(False)
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test3575', 'PASSING', result)

# Test 3373
# --- translated method: test3373 ---
scatterRenderer0 = ScatterRenderer()
legendItemCollection0 = scatterRenderer0.getLegendItems()
scatterRenderer0.setDefaultEntityRadius(0)
scatterRenderer0.setBaseShapesFilled(True)
lineRenderer3D0 = LineRenderer3D()
legendItem0 = lineRenderer3D0.getLegendItem(5, (-452))
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(lineRenderer3D0, )
__record_result__('test3373', 'PASSING', result)

# Test 6430
# --- translated method: test6430 ---
barRenderer0 = BarRenderer()
waterfallBarRenderer0 = WaterfallBarRenderer(barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT, barRenderer0.DEFAULT_VALUE_LABEL_PAINT, barRenderer0.DEFAULT_OUTLINE_PAINT)
object0 = waterfallBarRenderer0.clone()
jProgressBar0 = JProgressBar((-6), (-6))
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
lineRenderer3D0 = LineRenderer3D()
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
categoryAxis3D0 = CategoryAxis3D()
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), barRenderer0)
jFreeChart0 = JFreeChart("`LxLJe", categoryPlot0)
bufferedImage0 = jFreeChart0.createBufferedImage(87, 87)
bufferedImageRenderingSource0 = BufferedImageRenderingSource(bufferedImage0)
graphics2D0 = bufferedImageRenderingSource0.createGraphics2D()
plotOrientation0 = PlotOrientation.HORIZONTAL
compoundBorder0 = CompoundBorder()
rectangle0 = AbstractBorder.getInteriorRectangle(JObject(jProgressBar0, JClass("java.awt.Component")), JObject(compoundBorder0, JClass("javax.swing.border.Border")), 15, 10, 4, (-3511))
lengthAdjustmentType0 = LengthAdjustmentType.NO_CHANGE
rectangleAnchor0 = RectangleAnchor.CENTER
statisticalBarRenderer0 = StatisticalBarRenderer()
result = oracle_getLegendItems(statisticalBarRenderer0, )
__record_result__('test6430', 'PASSING', result)

# Test 12521
# --- translated method: test12521 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer(False, False)
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), minMaxCategoryRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test12521', 'PASSING', result)

# Test 12328
# --- translated method: test12328 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer(False, False)
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
valueAxis0 = None
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), minMaxCategoryRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
result = oracle_getLegendItems(minMaxCategoryRenderer0, )
__record_result__('test12328', 'PASSING', result)

# Test 7398
# --- translated method: test7398 ---
stackedBarRenderer3D0 = StackedBarRenderer3D()
result = oracle_getLegendItems(stackedBarRenderer3D0, )
__record_result__('test7398', 'PASSING', result)
