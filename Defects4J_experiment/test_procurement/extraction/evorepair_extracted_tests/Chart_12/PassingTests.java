// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.awt.BasicStroke;
import java.awt.CheckboxMenuItem;
import java.awt.Choice;
import java.awt.Color;
import java.awt.Component;
import java.awt.ComponentOrientation;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.Graphics2D;
import java.awt.Graphics;
import java.awt.Image;
import java.awt.Label;
import java.awt.Paint;
import java.awt.Point;
import java.awt.Polygon;
import java.awt.Rectangle;
import java.awt.RenderingHints;
import java.awt.ScrollPane;
import java.awt.Shape;
import java.awt.Stroke;
import java.awt.SystemColor;
import java.awt.color.ColorSpace;
import java.awt.color.ICC_Profile;
import java.awt.font.FontRenderContext;
import java.awt.geom.AffineTransform;
import java.awt.geom.Line2D;
import java.awt.geom.Point2D;
import java.awt.geom.Rectangle2D;
import java.awt.image.AffineTransformOp;
import java.awt.image.BufferedImage;
import java.awt.image.ByteLookupTable;
import java.awt.image.ColorConvertOp;
import java.awt.image.ConvolveOp;
import java.awt.image.DataBuffer;
import java.awt.image.DataBufferInt;
import java.awt.image.DataBufferShort;
import java.awt.image.DirectColorModel;
import java.awt.image.IndexColorModel;
import java.awt.image.Kernel;
import java.awt.image.LookupOp;
import java.awt.image.LookupTable;
import java.awt.image.MultiPixelPackedSampleModel;
import java.awt.image.Raster;
import java.awt.image.RescaleOp;
import java.awt.image.ShortLookupTable;
import java.io.PipedInputStream;
import java.io.PipedOutputStream;
import java.lang.System;
import java.lang.reflect.Array;
import java.math.BigInteger;
import java.sql.Connection;
import java.text.AttributedCharacterIterator;
import java.text.DateFormat;
import java.text.DecimalFormat;
import java.text.NumberFormat;
import java.text.ParsePosition;
import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneId;
import java.time.chrono.MinguoDate;
import java.time.temporal.ChronoUnit;
import java.util.Calendar;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.SimpleTimeZone;
import java.util.Stack;
import java.util.TimeZone;
import java.util.Vector;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import javax.accessibility.AccessibleContext;
import javax.swing.DefaultComboBoxModel;
import javax.swing.DefaultListCellRenderer;
import javax.swing.JApplet;
import javax.swing.JColorChooser;
import javax.swing.JComboBox;
import javax.swing.JEditorPane;
import javax.swing.JFormattedTextField;
import javax.swing.JFrame;
import javax.swing.JLayeredPane;
import javax.swing.JList;
import javax.swing.JOptionPane;
import javax.swing.JPasswordField;
import javax.swing.JPopupMenu;
import javax.swing.JScrollPane;
import javax.swing.JSpinner;
import javax.swing.JTabbedPane;
import javax.swing.JTable;
import javax.swing.JTextArea;
import javax.swing.JTextPane;
import javax.swing.JToolBar;
import javax.swing.JToolTip;
import javax.swing.JTree;
import javax.swing.TransferHandler;
import javax.swing.border.AbstractBorder;
import javax.swing.border.Border;
import javax.swing.border.SoftBevelBorder;
import javax.swing.plaf.basic.BasicTreeUI;
import javax.swing.plaf.metal.MetalTabbedPaneUI;
import javax.swing.plaf.metal.MetalTreeUI;
import javax.swing.plaf.multi.MultiListUI;
import javax.swing.plaf.multi.MultiTabbedPaneUI;
import javax.swing.plaf.multi.MultiTextUI;
import javax.swing.plaf.synth.SynthFormattedTextFieldUI;
import javax.swing.plaf.synth.SynthTreeUI;
import javax.swing.text.AttributeSet;
import javax.swing.text.DefaultCaret;
import javax.swing.text.DefaultStyledDocument;
import javax.swing.text.Element;
import javax.swing.text.GapContent;
import javax.swing.text.GlyphView;
import javax.swing.text.JTextComponent;
import javax.swing.text.LabelView;
import javax.swing.text.Position;
import javax.swing.text.Segment;
import javax.swing.text.SimpleAttributeSet;
import javax.swing.text.Style;
import javax.swing.text.StyleContext;
import javax.swing.text.StyledEditorKit;
import javax.swing.tree.DefaultTreeCellRenderer;
import javax.swing.undo.StateEdit;
import javax.swing.undo.StateEditable;
import javax.swing.undo.UndoManager;
import javax.swing.undo.UndoableEdit;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.mock.java.io.MockFile;
import org.evosuite.runtime.mock.java.text.MockDateFormat;
import org.evosuite.runtime.mock.java.text.MockSimpleDateFormat;
import org.evosuite.runtime.mock.java.time.MockClock;
import org.evosuite.runtime.mock.java.time.MockInstant;
import org.evosuite.runtime.mock.java.time.chrono.MockMinguoDate;
import org.evosuite.runtime.mock.java.util.MockCalendar;
import org.evosuite.runtime.mock.java.util.MockDate;
import org.evosuite.runtime.mock.java.util.MockGregorianCalendar;
import org.evosuite.runtime.mock.java.util.MockRandom;
import org.evosuite.runtime.testdata.EvoSuiteFile;
import org.evosuite.runtime.testdata.EvoSuiteURL;
import org.evosuite.runtime.testdata.FileSystemHandling;
import org.evosuite.runtime.testdata.NetworkHandling;
import org.jfree.chart.ChartPanel;
import org.jfree.chart.ChartRenderingInfo;
import org.jfree.chart.JFreeChart;
import org.jfree.chart.LegendItemCollection;
import org.jfree.chart.PolarChartPanel;
import org.jfree.chart.annotations.CategoryPointerAnnotation;
import org.jfree.chart.annotations.XYShapeAnnotation;
import org.jfree.chart.axis.Axis;
import org.jfree.chart.axis.AxisLocation;
import org.jfree.chart.axis.CategoryAxis3D;
import org.jfree.chart.axis.CategoryAxis;
import org.jfree.chart.axis.CyclicNumberAxis;
import org.jfree.chart.axis.DateAxis;
import org.jfree.chart.axis.DateTickUnit;
import org.jfree.chart.axis.ExtendedCategoryAxis;
import org.jfree.chart.axis.LogAxis;
import org.jfree.chart.axis.LogarithmicAxis;
import org.jfree.chart.axis.PeriodAxisLabelInfo;
import org.jfree.chart.axis.SegmentedTimeline;
import org.jfree.chart.axis.StandardTickUnitSource;
import org.jfree.chart.axis.SubCategoryAxis;
import org.jfree.chart.axis.SymbolAxis;
import org.jfree.chart.axis.TickUnit;
import org.jfree.chart.axis.TickUnits;
import org.jfree.chart.axis.ValueAxis;
import org.jfree.chart.block.BlockContainer;
import org.jfree.chart.block.FlowArrangement;
import org.jfree.chart.block.LabelBlock;
import org.jfree.chart.entity.ChartEntity;
import org.jfree.chart.entity.EntityCollection;
import org.jfree.chart.entity.StandardEntityCollection;
import org.jfree.chart.event.AxisChangeEvent;
import org.jfree.chart.event.ChartChangeEventType;
import org.jfree.chart.event.MarkerChangeEvent;
import org.jfree.chart.event.PlotChangeEvent;
import org.jfree.chart.event.TitleChangeEvent;
import org.jfree.chart.labels.CategorySeriesLabelGenerator;
import org.jfree.chart.plot.CategoryMarker;
import org.jfree.chart.plot.CategoryPlot;
import org.jfree.chart.plot.CombinedDomainCategoryPlot;
import org.jfree.chart.plot.CombinedRangeCategoryPlot;
import org.jfree.chart.plot.CombinedRangeXYPlot;
import org.jfree.chart.plot.CompassPlot;
import org.jfree.chart.plot.CrosshairState;
import org.jfree.chart.plot.DefaultDrawingSupplier;
import org.jfree.chart.plot.DrawingSupplier;
import org.jfree.chart.plot.IntervalMarker;
import org.jfree.chart.plot.MeterPlot;
import org.jfree.chart.plot.MultiplePiePlot;
import org.jfree.chart.plot.PieLabelDistributor;
import org.jfree.chart.plot.PiePlot3D;
import org.jfree.chart.plot.PiePlot;
import org.jfree.chart.plot.PiePlotState;
import org.jfree.chart.plot.Plot;
import org.jfree.chart.plot.PlotOrientation;
import org.jfree.chart.plot.PlotRenderingInfo;
import org.jfree.chart.plot.PlotState;
import org.jfree.chart.plot.PolarPlot;
import org.jfree.chart.plot.RingPlot;
import org.jfree.chart.plot.SpiderWebPlot;
import org.jfree.chart.plot.ThermometerPlot;
import org.jfree.chart.plot.ValueMarker;
import org.jfree.chart.plot.WaferMapPlot;
import org.jfree.chart.plot.XYPlot;
import org.jfree.chart.renderer.AbstractRenderer;
import org.jfree.chart.renderer.DefaultPolarItemRenderer;
import org.jfree.chart.renderer.WaferMapRenderer;
import org.jfree.chart.renderer.category.StatisticalBarRenderer;
import org.jfree.chart.renderer.category.WaterfallBarRenderer;
import org.jfree.chart.renderer.xy.StandardXYItemRenderer;
import org.jfree.chart.renderer.xy.XYBarRenderer;
import org.jfree.chart.renderer.xy.XYBlockRenderer;
import org.jfree.chart.renderer.xy.XYBoxAndWhiskerRenderer;
import org.jfree.chart.renderer.xy.XYDotRenderer;
import org.jfree.chart.text.TextFragment;
import org.jfree.chart.title.CompositeTitle;
import org.jfree.chart.title.LegendTitle;
import org.jfree.chart.title.TextTitle;
import org.jfree.chart.title.Title;
import org.jfree.chart.util.RectangleAnchor;
import org.jfree.chart.util.RectangleEdge;
import org.jfree.chart.util.RectangleInsets;
import org.jfree.chart.util.StandardGradientPaintTransformer;
import org.jfree.chart.util.TableOrder;
import org.jfree.data.category.CategoryDataset;
import org.jfree.data.category.DefaultCategoryDataset;
import org.jfree.data.category.DefaultIntervalCategoryDataset;
import org.jfree.data.gantt.TaskSeriesCollection;
import org.jfree.data.general.CombinedDataset;
import org.jfree.data.general.DatasetChangeEvent;
import org.jfree.data.general.DatasetChangeListener;
import org.jfree.data.general.DatasetGroup;
import org.jfree.data.general.DefaultKeyedValues2DDataset;
import org.jfree.data.general.DefaultPieDataset;
import org.jfree.data.general.DefaultValueDataset;
import org.jfree.data.general.SeriesChangeEvent;
import org.jfree.data.general.SeriesDataset;
import org.jfree.data.general.WaferMapDataset;
import org.jfree.data.jdbc.JDBCCategoryDataset;
import org.jfree.data.jdbc.JDBCPieDataset;
import org.jfree.data.jdbc.JDBCXYDataset;
import org.jfree.data.statistics.DefaultBoxAndWhiskerCategoryDataset;
import org.jfree.data.statistics.DefaultMultiValueCategoryDataset;
import org.jfree.data.statistics.DefaultStatisticalCategoryDataset;
import org.jfree.data.time.Day;
import org.jfree.data.time.DynamicTimeSeriesCollection;
import org.jfree.data.time.Hour;
import org.jfree.data.time.Millisecond;
import org.jfree.data.time.Minute;
import org.jfree.data.time.Month;
import org.jfree.data.time.Quarter;
import org.jfree.data.time.RegularTimePeriod;
import org.jfree.data.time.Second;
import org.jfree.data.time.SerialDate;
import org.jfree.data.time.SimpleTimePeriod;
import org.jfree.data.time.SpreadsheetDate;
import org.jfree.data.time.TimePeriodValues;
import org.jfree.data.time.TimePeriodValuesCollection;
import org.jfree.data.time.TimeSeries;
import org.jfree.data.time.TimeSeriesDataItem;
import org.jfree.data.time.Week;
import org.jfree.data.time.Year;
import org.jfree.data.xy.DefaultTableXYDataset;
import org.jfree.data.xy.DefaultWindDataset;
import org.jfree.data.xy.OHLCDataItem;
import org.jfree.data.xy.VectorSeriesCollection;
import org.jfree.data.xy.XYDataItem;
import org.jfree.data.xy.XYDataset;
import org.jfree.data.xy.XYIntervalSeries;
import org.jfree.data.xy.YIntervalSeriesCollection;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;
import sun.awt.SunHints;


public class PassingTests {

public void test29364()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29390()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29392()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29694()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29697()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29680()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      TableOrder tableOrder0 = TableOrder.BY_ROW;
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      double double0 = multiplePiePlot0.getLimit();
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      JFreeChart jFreeChart0 = new JFreeChart(")QWhAhv%iv^O", multiplePiePlot0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The 'pieChart' argument must be a chart based on a PiePlot.
      multiplePiePlot0.setPieChart(jFreeChart0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot((CategoryDataset) null);
      multiplePiePlot0.axisChanged((AxisChangeEvent) null);
      multiplePiePlot0.setLimit(0.0);
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      multiplePiePlot0.init((CategoryDataset) null);
      multiplePiePlot0.init((CategoryDataset) null);
      double double0 = multiplePiePlot0.getLimit();
      TableOrder tableOrder0 = multiplePiePlot0.getDataExtractOrder();
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      JFreeChart jFreeChart1 = multiplePiePlot0.getPieChart();
      multiplePiePlot0.setAggregatedItemsPaint(jFreeChart0.DEFAULT_BACKGROUND_PAINT);
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      AxisChangeEvent axisChangeEvent0 = new AxisChangeEvent(categoryAxis3D0);
      JFreeChart jFreeChart2 = axisChangeEvent0.getChart();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'pieChart' argument.
      multiplePiePlot0.setPieChart((JFreeChart) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Connection connection0 = null;
      JDBCCategoryDataset jDBCCategoryDataset0 = null;
      jDBCCategoryDataset0 = new JDBCCategoryDataset((Connection) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43238()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43247()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43552()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44467()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44784()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test45535()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3443()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      Object object0 = new Object();
      LegendTitle legendTitle0 = jFreeChart0.getLegend(10);
      LegendTitle legendTitle1 = jFreeChart0.getLegend(1);
      Object object1 = jFreeChart0.clone();
      boolean boolean0 = jFreeChart0.equals(object0);
      jFreeChart0.setTitle("");
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte) (-69);
      byte byte0 = (byte) (-8);
      byteArray0[1] = (byte) (-8);
      byteArray0[2] = (byte)12;
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel(1, (-764), byteArray0, byteArray0, byteArray0, byteArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      TableOrder tableOrder0 = multiplePiePlot0.getDataExtractOrder();
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      multiplePiePlot0.setDataset((CategoryDataset) null);
      boolean boolean0 = false;
      multiplePiePlot0.setOutlineVisible(false);
      double double0 = multiplePiePlot0.getLimit();
      CategoryDataset categoryDataset1 = multiplePiePlot0.getDataset();
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      TableOrder tableOrder1 = multiplePiePlot0.getDataExtractOrder();
      int int0 = 0;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Unknown color space
      ColorSpace.getInstance(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Comparable<DefaultTreeCellRenderer>[] comparableArray0 = (Comparable<DefaultTreeCellRenderer>[]) Array.newInstance(Comparable.class, 4);
      // Undeclared exception: org.jfree.data.time.TimePeriodFormatException
      // Can't evaluate the year.
      Month.parseMonth(".%hEOkgUM:lb'uF4e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44052()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44278()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44371()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44621()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47327()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47470()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Integer integer0 = JLayeredPane.MODAL_LAYER;
      boolean boolean0 = multiplePiePlot0.equals(integer0);
      Comparable<JTextPane>[] comparableArray0 = (Comparable<JTextPane>[]) Array.newInstance(Comparable.class, 6);
      int int0 = 0;
      Locale locale0 = Locale.JAPANESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 10
      DateFormat.getTimeInstance(10, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36752()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37110()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37723()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37736()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40103()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      multiplePiePlot0.init((CategoryDataset) null);
      multiplePiePlot0.setBackgroundImage((Image) null);
      TableOrder tableOrder0 = TableOrder.BY_COLUMN;
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      TableOrder tableOrder1 = multiplePiePlot0.getDataExtractOrder();
      Paint paint0 = multiplePiePlot0.getAggregatedItemsPaint();
      Paint paint1 = multiplePiePlot0.getAggregatedItemsPaint();
      short[] shortArray0 = new short[0];
      ShortLookupTable shortLookupTable0 = null;
      shortLookupTable0 = new ShortLookupTable(15, shortArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      String string0 = "r'2I";
      TimePeriodValues timePeriodValues0 = new TimePeriodValues(1.0F, "r'2I", "");
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 0, Size: 0
      timePeriodValues0.getTimePeriod(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43186()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44145()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44484()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44873()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test689()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Object object0 = new Object();
      boolean boolean0 = multiplePiePlot0.equals(taskSeriesCollection0);
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      int int0 = defaultKeyedValues2DDataset0.getColumnIndex(1.0F);
      multiplePiePlot0.setDataset(defaultKeyedValues2DDataset0);
      multiplePiePlot0.init(taskSeriesCollection0);
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Index out of range.
      jFreeChart0.getSubtitle((-990));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      XYBoxAndWhiskerRenderer xYBoxAndWhiskerRenderer0 = new XYBoxAndWhiskerRenderer();
      Paint paint0 = xYBoxAndWhiskerRenderer0.getBoxPaint();
      multiplePiePlot0.setAggregatedItemsPaint(paint0);
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      Number[][] numberArray0 = new Number[3][4];
      Number[] numberArray1 = new Number[4];
      numberArray1[0] = (Number) xYBoxAndWhiskerRenderer0.ZERO;
      numberArray1[1] = (Number) 10;
      numberArray1[2] = (Number) 10;
      numberArray1[3] = (Number) xYBoxAndWhiskerRenderer0.ZERO;
      numberArray0[0] = numberArray1;
      Number[] numberArray2 = new Number[4];
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 420, Size: 0
      taskSeriesCollection0.getPercentComplete(420, 10, 10);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup2()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      multiplePiePlot0.setLimit(0.0);
      SpiderWebPlot spiderWebPlot0 = new SpiderWebPlot();
      Stroke stroke0 = spiderWebPlot0.getAxisLineStroke();
      multiplePiePlot0.setOutlineStroke(stroke0);
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      defaultKeyedValues2DDataset0.removeValue(1.0F, 0.25);
      defaultKeyedValues2DDataset0.clear();
      multiplePiePlot0.setAggregatedItemsPaint(spiderWebPlot0.DEFAULT_LABEL_OUTLINE_PAINT);
      defaultKeyedValues2DDataset0.setValue((-1.7976931348623157E308), (Comparable) 0.01, (Comparable) 90.0);
      spiderWebPlot0.setForegroundAlpha(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 2, Size: 1
      defaultKeyedValues2DDataset0.getRowKey(2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29757()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29774()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30051()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30758()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      XYBoxAndWhiskerRenderer xYBoxAndWhiskerRenderer0 = new XYBoxAndWhiskerRenderer(0.0);
      Paint paint0 = xYBoxAndWhiskerRenderer0.getBoxPaint();
      WaterfallBarRenderer waterfallBarRenderer0 = new WaterfallBarRenderer(paint0, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT);
      CategoryPlot categoryPlot0 = waterfallBarRenderer0.getPlot();
      defaultMultiValueCategoryDataset0.removeChangeListener((DatasetChangeListener) null);
      Object object0 = defaultMultiValueCategoryDataset0.clone();
      DatasetGroup datasetGroup0 = new DatasetGroup("FL<3h+/!wm6/S6pi8");
      defaultMultiValueCategoryDataset0.setGroup(datasetGroup0);
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33627()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33612()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33599()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33920()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33921()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35648()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3833()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(91, 939, chartRenderingInfo0);
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      ChartEntity chartEntity0 = standardEntityCollection0.getEntity(0.0, (double) 91);
      PolarChartPanel polarChartPanel0 = null;
      polarChartPanel0 = new PolarChartPanel(jFreeChart0, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Color color0 = (Color)PiePlot.DEFAULT_LABEL_PAINT;
      multiplePiePlot0.setAggregatedItemsPaint(color0);
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      jFreeChart0.setAntiAlias(false);
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(10, 10, 0.0, 0.0, chartRenderingInfo0);
      jFreeChart0.setBorderVisible(true);
      boolean boolean0 = multiplePiePlot0.equals(jFreeChart0);
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      String string0 = multiplePiePlot0.getPlotType();
      multiplePiePlot0.setPieChart(jFreeChart0);
      Comparable<Integer>[] comparableArray0 = (Comparable<Integer>[]) Array.newInstance(Comparable.class, 1);
      comparableArray0[0] = (Comparable<Integer>) 10;
      Comparable<Object>[] comparableArray1 = (Comparable<Object>[]) Array.newInstance(Comparable.class, 1);
      SpreadsheetDate spreadsheetDate0 = null;
      spreadsheetDate0 = new SpreadsheetDate(2040, 10, 10);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup2()  throws Throwable  {
    try {
      CategoryDataset categoryDataset0 = null;
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot((CategoryDataset) null);
      ValueAxis valueAxis0 = null;
      CombinedRangeXYPlot combinedRangeXYPlot0 = new CombinedRangeXYPlot((ValueAxis) null);
      Rectangle2D.Float rectangle2D_Float0 = new Rectangle2D.Float(1.0F, 10, 3353.0F, 3353.0F);
      Dimension dimension0 = new Dimension();
      Dimension dimension1 = new Dimension(dimension0);
      AxisLocation axisLocation0 = combinedRangeXYPlot0.getRangeAxisLocation(10);
      Rectangle rectangle0 = new Rectangle(dimension1);
      Rectangle2D rectangle2D0 = rectangle2D_Float0.createIntersection(rectangle0);
      Paint paint0 = combinedRangeXYPlot0.getRangeZeroBaselinePaint();
      XYShapeAnnotation xYShapeAnnotation0 = new XYShapeAnnotation(rectangle2D0, combinedRangeXYPlot0.DEFAULT_CROSSHAIR_STROKE, combinedRangeXYPlot0.DEFAULT_CROSSHAIR_PAINT, paint0);
      JFreeChart jFreeChart0 = new JFreeChart(multiplePiePlot0);
      RenderingHints renderingHints0 = jFreeChart0.getRenderingHints();
      ColorConvertOp colorConvertOp0 = new ColorConvertOp(renderingHints0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Width (0) and height (0) cannot be <= 0
      jFreeChart0.createBufferedImage(0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12038()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12366()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12597()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13032()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2654()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      Object object0 = taskSeriesCollection0.clone();
      Object object1 = multiplePiePlot0.clone();
      SeriesChangeEvent seriesChangeEvent0 = new SeriesChangeEvent(object1);
      DefaultPolarItemRenderer defaultPolarItemRenderer0 = new DefaultPolarItemRenderer();
      DrawingSupplier drawingSupplier0 = defaultPolarItemRenderer0.getDrawingSupplier();
      multiplePiePlot0.setDrawingSupplier((DrawingSupplier) null);
      taskSeriesCollection0.seriesChanged(seriesChangeEvent0);
      multiplePiePlot0.init(taskSeriesCollection0);
      multiplePiePlot0.init(taskSeriesCollection0);
      double double0 = multiplePiePlot0.getLimit();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(12, 1, chartRenderingInfo0);
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      Rectangle2D rectangle2D0 = null;
      PolarChartPanel polarChartPanel0 = null;
      polarChartPanel0 = new PolarChartPanel(jFreeChart0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test428()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      defaultCategoryDataset0.addValue((-3491.7693), (Comparable) 10, (Comparable) 1.0F);
      multiplePiePlot0.init(defaultCategoryDataset0);
      LegendItemCollection legendItemCollection0 = multiplePiePlot0.getLegendItems();
      boolean boolean0 = false;
      XYIntervalSeries xYIntervalSeries0 = new XYIntervalSeries(1.0F, true, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 0, Size: 0
      xYIntervalSeries0.getXLowValue(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      multiplePiePlot0.init(defaultCategoryDataset0);
      LegendItemCollection legendItemCollection0 = multiplePiePlot0.getLegendItems();
      boolean boolean0 = false;
      XYIntervalSeries xYIntervalSeries0 = new XYIntervalSeries(1.0F, true, false);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYIntervalSeries0.getDataItem((-905));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup3()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Plot plot0 = multiplePiePlot0.getParent();
      multiplePiePlot0.setParent((Plot) null);
      multiplePiePlot0.zoom(2500.0);
      multiplePiePlot0.setNoDataMessage("<W1s?V,$^V'xx<6|");
      multiplePiePlot0.setLimit(0.0);
      multiplePiePlot0.setOutlineVisible(true);
      Object object0 = multiplePiePlot0.clone();
      boolean boolean0 = multiplePiePlot0.equals(object0);
      multiplePiePlot0.setAggregatedItemsPaint(plot0.DEFAULT_BACKGROUND_PAINT);
      String string0 = multiplePiePlot0.getPlotType();
      Paint paint0 = multiplePiePlot0.getAggregatedItemsPaint();
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      String string1 = multiplePiePlot0.getPlotType();
      multiplePiePlot0.setLimit(0.0);
      int int0 = 0;
      int int1 = 360;
      byte[] byteArray0 = new byte[7];
      byte byte0 = (byte)0;
      byteArray0[0] = (byte)0;
      byte byte1 = (byte)0;
      byteArray0[1] = (byte)0;
      byte byte2 = (byte) (-41);
      byteArray0[2] = (byte) (-41);
      byte byte3 = (byte)3;
      byteArray0[3] = (byte)3;
      byte byte4 = (byte)55;
      byteArray0[4] = (byte)55;
      byteArray0[5] = (byte)0;
      byte byte5 = (byte)6;
      byteArray0[6] = (byte)6;
      int int2 = 220;
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel(0, 360, byteArray0, 220, true, (byte)0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44389()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44736()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44737()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test46029()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test46()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      multiplePiePlot0.fireChangeEvent();
      multiplePiePlot0.setNoDataMessage("Xun Kang");
      double double0 = multiplePiePlot0.getLimit();
      DefaultValueDataset defaultValueDataset0 = new DefaultValueDataset();
      defaultValueDataset0.removeChangeListener(multiplePiePlot0);
      ThermometerPlot thermometerPlot0 = new ThermometerPlot(defaultValueDataset0);
      WaferMapPlot waferMapPlot0 = new WaferMapPlot((WaferMapDataset) null);
      boolean boolean0 = defaultValueDataset0.hasListener(waferMapPlot0);
      Object object0 = defaultValueDataset0.clone();
      RectangleInsets rectangleInsets0 = thermometerPlot0.getPadding();
      String string0 = rectangleInsets0.toString();
      multiplePiePlot0.setInsets(rectangleInsets0);
      String string1 = multiplePiePlot0.getPlotType();
      Paint paint0 = multiplePiePlot0.getAggregatedItemsPaint();
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      Paint paint1 = multiplePiePlot0.getAggregatedItemsPaint();
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      LogAxis logAxis0 = new LogAxis("Meter_Plot");
      AxisChangeEvent axisChangeEvent0 = new AxisChangeEvent(logAxis0);
      JFreeChart jFreeChart0 = axisChangeEvent0.getChart();
      double double1 = 1806.5560872;
      PolarChartPanel polarChartPanel0 = null;
      polarChartPanel0 = new PolarChartPanel((JFreeChart) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup4()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      double double0 = multiplePiePlot0.getLimit();
      JSpinner jSpinner0 = new JSpinner();
      jSpinner0.firePropertyChange(",f+vr:V$~\"8;xWE", 10, 3680);
      AccessibleContext accessibleContext0 = jSpinner0.getAccessibleContext();
      JToolTip jToolTip0 = jSpinner0.createToolTip();
      int int0 = 0;
      int int1 = 1186;
      int int2 = 577;
      int[] intArray0 = new int[1];
      intArray0[0] = 1;
      BigInteger bigInteger0 = BigInteger.ZERO;
      IndexColorModel indexColorModel0 = null;
      indexColorModel0 = new IndexColorModel((-545), 0, intArray0, 0, (-1), bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40641()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40664()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40734()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test41058()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test41350()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36659()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      int int0 = 51;
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(10, 51, (double) 10, (double) 1.0F, chartRenderingInfo0);
      jFreeChart0.setBackgroundPaint(multiplePiePlot0.DEFAULT_BACKGROUND_PAINT);
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      JTabbedPane jTabbedPane0 = null;
      jTabbedPane0 = new JTabbedPane(2, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38_dup1()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      JDBCCategoryDataset jDBCCategoryDataset0 = null;
      jDBCCategoryDataset0 = new JDBCCategoryDataset("org.jfree.chart.plot.DatasetRenderingOrder", "^b", "", "K,A");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47495()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47477()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43198()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43522()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test45461()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      Stack<Object> stack0 = new Stack<Object>();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(10, 10, chartRenderingInfo0);
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      LegendTitle legendTitle0 = new LegendTitle(multiplePiePlot0);
      Rectangle2D rectangle2D0 = legendTitle0.getBounds();
      CrosshairState crosshairState0 = new CrosshairState(true);
      Point2D point2D0 = crosshairState0.getAnchor();
      PlotState plotState0 = new PlotState();
      PlotRenderingInfo plotRenderingInfo0 = new PlotRenderingInfo(chartRenderingInfo0);
      multiplePiePlot0.draw(graphics2D0, rectangle2D0, (Point2D) null, plotState0, plotRenderingInfo0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 10, Size: 0
      defaultMultiValueCategoryDataset0.getValues(10, (-150));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test641()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      multiplePiePlot0.setForegroundAlpha(0.0F);
      Paint paint0 = multiplePiePlot0.getAggregatedItemsPaint();
      Paint paint1 = multiplePiePlot0.getAggregatedItemsPaint();
      String string0 = multiplePiePlot0.getPlotType();
      Paint paint2 = multiplePiePlot0.getAggregatedItemsPaint();
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      multiplePiePlot0.setLimit((-876.1020352021169));
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      multiplePiePlot0.setAggregatedItemsKey(comparable0);
      CategoryDataset categoryDataset1 = multiplePiePlot0.getDataset();
      Plot plot0 = multiplePiePlot0.getParent();
      JFreeChart jFreeChart0 = null;
      jFreeChart0 = new JFreeChart("Multiple Pie Plot", (Plot) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test50()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      BasicStroke basicStroke0 = (BasicStroke)PiePlot.DEFAULT_LABEL_OUTLINE_STROKE;
      multiplePiePlot0.setOutlineStroke(basicStroke0);
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      WaferMapRenderer waferMapRenderer0 = new WaferMapRenderer(44, 10);
      Paint paint0 = waferMapRenderer0.lookupSeriesFillPaint((-1489));
      Paint paint1 = waferMapRenderer0.getItemLabelPaint((-1489), 1383);
      Stroke stroke0 = waferMapRenderer0.lookupSeriesStroke(1211);
      Paint paint2 = waferMapRenderer0.getSeriesOutlinePaint(4163);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'paint' argument.
      multiplePiePlot0.setAggregatedItemsPaint((Paint) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'pieChart' argument.
      multiplePiePlot0.setPieChart((JFreeChart) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42726()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42762()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43066()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43377()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43727()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24222()  throws Throwable  {
    try {
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(10, 87, chartRenderingInfo0);
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      MultiTabbedPaneUI multiTabbedPaneUI0 = new MultiTabbedPaneUI();
      JTabbedPane jTabbedPane0 = null;
      jTabbedPane0 = new JTabbedPane(1786);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test210()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      LegendItemCollection legendItemCollection0 = multiplePiePlot0.getLegendItems();
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      multiplePiePlot0.setDataset(taskSeriesCollection0);
      multiplePiePlot0.setDataset(taskSeriesCollection0);
      ExtendedCategoryAxis extendedCategoryAxis0 = new ExtendedCategoryAxis("");
      DefaultBoxAndWhiskerCategoryDataset defaultBoxAndWhiskerCategoryDataset0 = new DefaultBoxAndWhiskerCategoryDataset();
      multiplePiePlot0.init(defaultBoxAndWhiskerCategoryDataset0);
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      multiplePiePlot0.setDataset(defaultStatisticalCategoryDataset0);
      TableOrder tableOrder0 = multiplePiePlot0.getDataExtractOrder();
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      CheckboxMenuItem checkboxMenuItem0 = null;
      checkboxMenuItem0 = new CheckboxMenuItem("Null 'category2' argument.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      boolean boolean0 = multiplePiePlot0.equals(comparable0);
      Graphics2D graphics2D0 = null;
      DefaultStyledDocument defaultStyledDocument0 = new DefaultStyledDocument();
      JPasswordField jPasswordField0 = new JPasswordField(defaultStyledDocument0, "zK-z", 10);
      JTextComponent.AccessibleJTextComponent jTextComponent_AccessibleJTextComponent0 = jPasswordField0.new AccessibleJTextComponent();
      Rectangle rectangle0 = jTextComponent_AccessibleJTextComponent0.getCharacterBounds(10);
      JFreeChart jFreeChart0 = new JFreeChart("zK-z", multiplePiePlot0);
      PolarChartPanel polarChartPanel0 = null;
      polarChartPanel0 = new PolarChartPanel(jFreeChart0, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      DefaultCategoryDataset defaultCategoryDataset0 = new DefaultCategoryDataset();
      List list0 = defaultCategoryDataset0.getRowKeys();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup5()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = new JFreeChart(multiplePiePlot0);
      jFreeChart0.setBackgroundImageAlignment(10);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The 'pieChart' argument must be a chart based on a PiePlot.
      multiplePiePlot0.setPieChart(jFreeChart0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37856()  throws Throwable  {
    try {
      DefaultMultiValueCategoryDataset defaultMultiValueCategoryDataset0 = new DefaultMultiValueCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultMultiValueCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37912()  throws Throwable  {
    try {
      DefaultStatisticalCategoryDataset defaultStatisticalCategoryDataset0 = new DefaultStatisticalCategoryDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultStatisticalCategoryDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38236()  throws Throwable  {
    try {
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(taskSeriesCollection0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38226()  throws Throwable  {
    try {
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      MultiplePiePlot multiplePiePlot0 = null;
      multiplePiePlot0 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21161()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot((CategoryDataset) null);
      CategoryAxis3D categoryAxis3D0 = new CategoryAxis3D();
      categoryAxis3D0.setTickLabelsVisible(false);
      Font font0 = categoryAxis3D0.getLabelFont();
      multiplePiePlot0.setNoDataMessageFont(font0);
      Paint paint0 = multiplePiePlot0.getAggregatedItemsPaint();
      String string0 = multiplePiePlot0.getPlotType();
      Object object0 = multiplePiePlot0.clone();
      boolean boolean0 = multiplePiePlot0.equals(object0);
      multiplePiePlot0.init((CategoryDataset) null);
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      StandardEntityCollection standardEntityCollection0 = new StandardEntityCollection();
      ChartRenderingInfo chartRenderingInfo0 = new ChartRenderingInfo(standardEntityCollection0);
      BufferedImage bufferedImage0 = jFreeChart0.createBufferedImage(10, 12, chartRenderingInfo0);
      multiplePiePlot0.setNoDataMessage("Multiple Pie Plot");
      Graphics2D graphics2D0 = bufferedImage0.createGraphics();
      SynthFormattedTextFieldUI synthFormattedTextFieldUI0 = new SynthFormattedTextFieldUI();
      StyleContext styleContext0 = StyleContext.getDefaultStyleContext();
      Graphics2D graphics2D1 = bufferedImage0.createGraphics();
      DefaultStyledDocument defaultStyledDocument0 = new DefaultStyledDocument(styleContext0);
      JTextArea jTextArea0 = new JTextArea(defaultStyledDocument0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      synthFormattedTextFieldUI0.modelToView((JTextComponent) jTextArea0, 10);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test80()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      TableOrder tableOrder0 = TableOrder.BY_COLUMN;
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      DefaultKeyedValues2DDataset defaultKeyedValues2DDataset0 = new DefaultKeyedValues2DDataset();
      defaultKeyedValues2DDataset0.validateObject();
      multiplePiePlot0.setDataset(defaultKeyedValues2DDataset0);
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      MultiplePiePlot multiplePiePlot1 = new MultiplePiePlot(defaultKeyedValues2DDataset0);
      Object object0 = multiplePiePlot1.clone();
      boolean boolean0 = multiplePiePlot0.equals(object0);
      multiplePiePlot0.setAggregatedItemsPaint(multiplePiePlot1.DEFAULT_OUTLINE_PAINT);
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      defaultKeyedValues2DDataset0.setValue((Number) 10, (Comparable) 10, (Comparable) 10);
      double double0 = multiplePiePlot1.getLimit();
      String string0 = multiplePiePlot0.getPlotType();
      multiplePiePlot1.setBackgroundImageAlpha(1.0F);
      WaferMapDataset waferMapDataset0 = new WaferMapDataset(10, (-2423), 1.0F);
      DatasetGroup datasetGroup0 = waferMapDataset0.getGroup();
      multiplePiePlot0.setDatasetGroup(datasetGroup0);
      multiplePiePlot1.setBackgroundImageAlignment(10);
      TableOrder tableOrder1 = multiplePiePlot0.getDataExtractOrder();
      LegendItemCollection legendItemCollection0 = multiplePiePlot1.getLegendItems();
      Comparable comparable0 = multiplePiePlot1.getAggregatedItemsKey();
      CategoryDataset categoryDataset1 = multiplePiePlot1.getDataset();
      double double1 = multiplePiePlot1.getLimit();
      multiplePiePlot1.setLimit(10);
      String string1 = multiplePiePlot0.getPlotType();
      CategoryDataset categoryDataset2 = multiplePiePlot0.getDataset();
      Comparable comparable1 = multiplePiePlot1.getAggregatedItemsKey();
      JFreeChart jFreeChart0 = multiplePiePlot1.getPieChart();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Width (10) and height (-647) cannot be <= 0
      jFreeChart0.createBufferedImage(10, (-647));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      Comparable comparable0 = multiplePiePlot0.getAggregatedItemsKey();
      CyclicNumberAxis cyclicNumberAxis0 = new CyclicNumberAxis(10, (-4449.36052));
      AxisChangeEvent axisChangeEvent0 = new AxisChangeEvent(cyclicNumberAxis0);
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      axisChangeEvent0.setChart(jFreeChart0);
      JFreeChart jFreeChart1 = axisChangeEvent0.getChart();
      multiplePiePlot0.setPieChart(jFreeChart1);
      TableOrder tableOrder0 = multiplePiePlot0.getDataExtractOrder();
      LegendItemCollection legendItemCollection0 = multiplePiePlot0.getLegendItems();
      Comparable<Integer>[] comparableArray0 = (Comparable<Integer>[]) Array.newInstance(Comparable.class, 7);
      comparableArray0[0] = (Comparable<Integer>) 15;
      comparableArray0[1] = (Comparable<Integer>) 500;
      comparableArray0[2] = (Comparable<Integer>) 15;
      comparableArray0[3] = (Comparable<Integer>) 500;
      comparableArray0[4] = (Comparable<Integer>) 500;
      comparableArray0[5] = (Comparable<Integer>) 10;
      comparableArray0[6] = (Comparable<Integer>) 15;
      Number[][] numberArray0 = new Number[1][8];
      Number[] numberArray1 = new Number[4];
      numberArray1[0] = (Number) 0.5F;
      numberArray1[1] = (Number) 15;
      numberArray1[2] = (Number) 0.05;
      numberArray1[3] = (Number) 1.0F;
      numberArray0[0] = numberArray1;
      DefaultIntervalCategoryDataset defaultIntervalCategoryDataset0 = null;
      defaultIntervalCategoryDataset0 = new DefaultIntervalCategoryDataset(comparableArray0, comparableArray0, numberArray0, numberArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup6()  throws Throwable  {
    try {
      MultiplePiePlot multiplePiePlot0 = new MultiplePiePlot();
      JFreeChart jFreeChart0 = multiplePiePlot0.getPieChart();
      CategoryDataset categoryDataset0 = multiplePiePlot0.getDataset();
      multiplePiePlot0.init((CategoryDataset) null);
      multiplePiePlot0.setAggregatedItemsKey(15);
      TableOrder tableOrder0 = TableOrder.BY_COLUMN;
      multiplePiePlot0.setDataExtractOrder(tableOrder0);
      multiplePiePlot0.setDataset((CategoryDataset) null);
      int int0 = 63;
      BufferedImage bufferedImage0 = null;
      bufferedImage0 = new BufferedImage(63, 65535, (-53));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}