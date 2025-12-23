// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.StringWriter;
import java.lang.System;
import java.nio.CharBuffer;
import java.nio.charset.Charset;
import java.text.ChoiceFormat;
import java.text.DateFormat;
import java.text.DateFormatSymbols;
import java.text.DecimalFormat;
import java.text.DecimalFormatSymbols;
import java.text.FieldPosition;
import java.text.Format;
import java.text.NumberFormat;
import java.text.ParsePosition;
import java.time.Clock;
import java.time.Instant;
import java.time.OffsetTime;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;
import java.time.zone.ZoneRules;
import java.util.Calendar;
import java.util.Collection;
import java.util.Date;
import java.util.GregorianCalendar;
import java.util.LinkedHashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.SimpleTimeZone;
import java.util.TimeZone;
import org.apache.commons.lang.time.FastDateFormat;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.mock.java.text.MockSimpleDateFormat;
import org.evosuite.runtime.mock.java.time.MockClock;
import org.evosuite.runtime.mock.java.time.MockInstant;
import org.evosuite.runtime.mock.java.time.MockOffsetTime;
import org.evosuite.runtime.mock.java.time.MockZonedDateTime;
import org.evosuite.runtime.mock.java.time.chrono.MockMinguoDate;
import org.evosuite.runtime.mock.java.util.MockCalendar;
import org.evosuite.runtime.mock.java.util.MockDate;
import org.evosuite.runtime.mock.java.util.MockGregorianCalendar;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;
import sun.util.calendar.ZoneInfo;


public class FailingTests {

public void test100()  throws Throwable  {
    try {
      int int0 = (-1606);
      TimeZone timeZone0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1606
      FastDateFormat.getDateTimeInstance((-1061), (-1606), (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance((-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.ITALY;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("", locale0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getTimeInstance(3, locale0);
      Locale locale1 = fastDateFormat0.getLocale();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance_original(2);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 122
      FastDateFormat.getDateTimeInstance(0, 122);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      int int0 = (-4167);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = new Locale("", "");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -4167
      FastDateFormat.getDateTimeInstance((-4167), 0, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2290()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("yyyy-M-d", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES;
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) null, locale_FilteringMode0);
      List<Locale> list1 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getTimeInstance(2, timeZone0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 31
      FastDateFormat.getDateTimeInstance(31, 3, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1152()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      ParsePosition parsePosition0 = new ParsePosition(2);
      Object object0 = fastDateFormat0.parseObject("", parsePosition0);
      ParsePosition parsePosition1 = new ParsePosition(1);
      parsePosition1.setIndex(3);
      Object object1 = fastDateFormat0.parseObject("/J$D?Wrw6m8q", parsePosition1);
      List list0 = fastDateFormat0.parsePattern();
      String string0 = fastDateFormat0.getPattern();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "1OP");
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 106
      FastDateFormat.getDateTimeInstance(6, 106, (TimeZone) simpleTimeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test881()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      int int0 = 0;
      String string0 = timeZone0.getDisplayName(false, 0);
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0);
      TimeZone timeZone1 = fastDateFormat0.getTimeZone();
      Locale locale1 = fastDateFormat0.getLocale();
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      Locale locale2 = Locale.PRC;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 366
      FastDateFormat.getDateTimeInstance(366, 1, timeZone1, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1561()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ITALIAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 2130
      FastDateFormat.getDateTimeInstance(1267, 2130, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test918()  throws Throwable  {
    try {
      int int0 = (-425);
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = Locale.PRC;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -425
      FastDateFormat.getDateTimeInstance((-425), (-425), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2375()  throws Throwable  {
    try {
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = Locale.PRC;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -425
      FastDateFormat.getDateTimeInstance((-425), (-425), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2010()  throws Throwable  {
    try {
      DecimalFormat decimalFormat0 = new DecimalFormat();
      Locale locale0 = Locale.PRC;
      String string0 = locale0.getDisplayCountry(locale0);
      String string1 = locale0.getDisplayVariant(locale0);
      Locale locale1 = Locale.KOREAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 96
      FastDateFormat.getDateTimeInstance(5, 96);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2026()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      Locale locale1 = Locale.JAPAN;
      String string0 = locale1.getDisplayVariant(locale0);
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance_original(0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance_original(0, 0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 105
      FastDateFormat.getDateTimeInstance(1, 105);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test929()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0);
      DecimalFormat decimalFormat0 = new DecimalFormat();
      Locale locale0 = Locale.PRC;
      Locale locale1 = new Locale("");
      String string0 = locale0.getDisplayCountry(locale1);
      String string1 = locale1.getDisplayVariant(locale0);
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(3, locale2);
      int int0 = 0;
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance_original(2, 3);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 96
      FastDateFormat.getDateTimeInstance(5, 96);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALIAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1840
      FastDateFormat.getDateTimeInstance(0, (-1840), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58_dup1()  throws Throwable  {
    try {
      int int0 = (-1651);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1651
      FastDateFormat.getDateTimeInstance((-1651), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      int int0 = 1524;
      Locale locale0 = Locale.CHINA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1524
      FastDateFormat.getDateTimeInstance(1, 1524, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (Locale) null);
      String string0 = "";
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      ZoneId zoneId0 = timeZone0.toZoneId();
      boolean boolean0 = timeZone0.observesDaylightTime();
      TimeZone timeZone1 = TimeZone.getTimeZone(zoneId0);
      ZoneId zoneId1 = timeZone1.toZoneId();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, (Locale) null);
      FastDateFormat fastDateFormat2 = FastDateFormat.getTimeInstance(0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getInstance();
      ZoneId zoneId2 = timeZone1.toZoneId();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 2968
      FastDateFormat.getDateTimeInstance(2, 2968, timeZone1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      int int0 = (-43);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -43
      FastDateFormat.getDateTimeInstance((-43), (-43));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1697()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      MockDate mockDate0 = new MockDate();
      String string0 = fastDateFormat0.format((Date) mockDate0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("h:mm:ss a z", locale0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      Locale locale1 = Locale.KOREAN;
      Locale locale2 = Locale.US;
      Locale locale3 = locale2.stripExtensions();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 355
      FastDateFormat.getDateTimeInstance(97, 355, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1679()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "pl)lr}$");
      Locale locale0 = Locale.TAIWAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (TimeZone) simpleTimeZone0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 95
      FastDateFormat.getDateTimeInstance(2, 95);
    }

public void test1785()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      int int0 = 964;
      String string1 = "o=6";
      int int1 = 10;
      int int2 = (-1);
      int int3 = (-4424);
      int int4 = 2059;
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(964, "org.apache.commons.lang.time.FastDateFormat$TwoDigitYearField");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 113
      FastDateFormat.getDateTimeInstance((-806), 113, (TimeZone) simpleTimeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1710()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 109
      FastDateFormat.getDateTimeInstance(1, 109, (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1239()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone.setDefault(timeZone0);
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0, timeZone0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -831
      FastDateFormat.getDateTimeInstance((-831), 0, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1730()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      MockDate mockDate0 = new MockDate();
      String string0 = fastDateFormat0.format((Date) mockDate0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      Locale locale1 = new Locale("$qV", "yyyy'\uB144' M'\uC6D4' d'\uC77C' '('EE')' a h'\uC2DC' mm'\uBD84' ss'\uCD08' z", "defects4j.instrumentation.enabled");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5
      FastDateFormat.getDateTimeInstance(5, 0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1118()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -5
      FastDateFormat.getDateTimeInstance(0, (-5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1930()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.FRENCH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      int int1 = 90;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 90
      FastDateFormat.getDateTimeInstance(1, 90);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1978()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      String string1 = fastDateFormat1.format(5L);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      TimeZone timeZone0 = TimeZone.getDefault();
      String string2 = "St4xhw6/[";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 13
      FastDateFormat.getDateTimeInstance(2, 13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1616()  throws Throwable  {
    try {
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateTimeInstance((-1), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1417()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      String string1 = fastDateFormat1.format(5L);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone.setDefault(simpleTimeZone0);
      String string2 = "St4xhw6/[";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 13
      FastDateFormat.getDateTimeInstance(2, 13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1193()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 109
      FastDateFormat.getDateTimeInstance(1, 109, (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test945()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(1, (-1), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test921()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(1, (-1), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test669()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("");
      List list0 = fastDateFormat0.parsePattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(3, "R.2QI6kC'e$N\"u");
      Locale locale0 = Locale.TAIWAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateTimeInstance((-1), 3, (TimeZone) simpleTimeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test556()  throws Throwable  {
    try {
      int int0 = 1417;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1417
      FastDateFormat.getDateTimeInstance(1417, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test515()  throws Throwable  {
    try {
      String string0 = ",otm0>y";
      int int0 = (-2531);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -2531
      FastDateFormat.getDateTimeInstance(0, (-2531));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test82()  throws Throwable  {
    try {
      int int0 = (-459);
      String string0 = "wNp:Q";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-459), "wNp:Q");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -459
      FastDateFormat.getDateTimeInstance((-459), (-459), (TimeZone) simpleTimeZone0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(63, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1314()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1564
      FastDateFormat.getDateTimeInstance((-1), (-1564));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup1()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 122
      FastDateFormat.getDateTimeInstance(0, 122, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      Locale locale0 = new Locale("w", "(3u,KS-<q", "O_i?dC-ws");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 4
      FastDateFormat.getDateTimeInstance(4, 4, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedList<Locale.LanguageRange> linkedList1 = new LinkedList<Locale.LanguageRange>();
      Set<String> set0 = ZoneId.getAvailableZoneIds();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList1, (Collection<String>) set0, locale_FilteringMode0);
      List<String> list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode0);
      List<String> list2 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 2715
      FastDateFormat.getDateTimeInstance(2715, 2715, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4104()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 82
      FastDateFormat.getDateTimeInstance(578, 82);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3766()  throws Throwable  {
    try {
      int int0 = 45;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(45, 31, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3926()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 45
      FastDateFormat.getDateTimeInstance(45, 0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1294()  throws Throwable  {
    try {
      Locale locale0 = new Locale("org.apache.commons.lang.tie.FastDateFormat$TwentyFourHourField", "org.apache.commons.lang.tie.FastDateFormat$TwentyFourHourField");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -279
      FastDateFormat.getDateTimeInstance((-332), (-279), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3858()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(1, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 578
      FastDateFormat.getDateTimeInstance(1, 578);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1691()  throws Throwable  {
    try {
      int int0 = 45;
      int int1 = 31;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(45, 31, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2123()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, (TimeZone) null);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 8
      FastDateFormat.getDateTimeInstance(0, 8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1100()  throws Throwable  {
    try {
      ParsePosition parsePosition0 = new ParsePosition((-1294));
      Locale locale0 = Locale.ROOT;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1294
      FastDateFormat.getDateTimeInstance((-1294), (-1294));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test453()  throws Throwable  {
    try {
      int int0 = 45;
      int int1 = 0;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 45
      FastDateFormat.getDateTimeInstance(45, 0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup1()  throws Throwable  {
    try {
      int int0 = 45;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 45
      FastDateFormat.getDateTimeInstance(45, 0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      int int0 = 48;
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-1832), "org.apache.commons.lang.time.FastDateFormat$UnpaddedNumberField");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 48
      FastDateFormat.getDateTimeInstance(1, 48, (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup2()  throws Throwable  {
    try {
      ZoneOffset zoneOffset0 = ZoneOffset.MAX;
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      Locale locale0 = new Locale("", "");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1294
      FastDateFormat.getDateTimeInstance((-1294), (-1294), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test225()  throws Throwable  {
    try {
      Locale locale0 = Locale.FRENCH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 6
      FastDateFormat.getDateTimeInstance(6, 1, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2404()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -525
      FastDateFormat.getDateTimeInstance((-525), (-525));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4304()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("dtdMr");
      Locale locale0 = Locale.CHINA;
      String string0 = locale0.getDisplayScript(locale0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(216, ">sX]G?3|A`D3jS= @8");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2099
      FastDateFormat.getDateTimeInstance(2099, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3866()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 97
      FastDateFormat.getDateTimeInstance(97, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4387()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 573
      FastDateFormat.getDateTimeInstance(2, 573);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3267()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1);
      Locale locale0 = Locale.UK;
      Locale locale1 = Locale.TRADITIONAL_CHINESE;
      String string0 = locale1.getDisplayName();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 83
      FastDateFormat.getDateTimeInstance(90, 83, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4079()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 77
      FastDateFormat.getDateTimeInstance(77, 77);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4921()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CANADA_FRENCH;
      Locale locale1 = Locale.CANADA_FRENCH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateTimeInstance(95, 1, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4877()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CANADA;
      Locale locale1 = Locale.CANADA_FRENCH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateTimeInstance(95, 1, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3760()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      Set<Character> set0 = locale0.getExtensionKeys();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 39
      FastDateFormat.getDateTimeInstance(39, 39, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4008()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 2766
      FastDateFormat.getDateTimeInstance(114, 2766);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1792()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      Locale locale0 = Locale.UK;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1889
      FastDateFormat.getDateTimeInstance(0, 1889, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1043()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("dtdMr");
      Locale locale0 = Locale.CHINA;
      String string0 = locale0.getDisplayScript(locale0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(216, ">sX]G?3|A`D3jS= @8");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2099
      FastDateFormat.getDateTimeInstance(2099, 1, (TimeZone) simpleTimeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test723()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      Locale locale0 = Locale.UK;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1889
      FastDateFormat.getDateTimeInstance(50, 1889, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test493()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("");
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(2, "");
      simpleTimeZone0.setEndRule(81, 0, 0, 112, true);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 112
      FastDateFormat.getDateTimeInstance(112, 3, (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup2()  throws Throwable  {
    try {
      int int0 = 369;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -109
      FastDateFormat.getDateTimeInstance(369, (-109));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      int int0 = (-3);
      Locale locale0 = Locale.GERMAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -2144
      FastDateFormat.getDateTimeInstance((-3), (-2144), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      Locale locale0 = Locale.UK;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1218
      FastDateFormat.getDateTimeInstance((-151), 1218, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test396()  throws Throwable  {
    try {
      int int0 = 796;
      String string0 = "[Defects4J_BugReport_Violation]";
      TimeZone timeZone0 = TimeZone.getTimeZone("[Defects4J_BugReport_Violation]");
      String string1 = "";
      timeZone0.setID("");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 796
      FastDateFormat.getDateTimeInstance(796, 796, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test152()  throws Throwable  {
    try {
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -73
      FastDateFormat.getDateTimeInstance(0, (-73), timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test238()  throws Throwable  {
    try {
      int int0 = 1;
      Locale locale0 = Locale.US;
      Object object0 = locale0.clone();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 100
      FastDateFormat.getDateTimeInstance(100, 100, (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88_dup1()  throws Throwable  {
    try {
      int int0 = 4244;
      int int1 = 933;
      Locale locale0 = Locale.TAIWAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 933
      FastDateFormat.getDateTimeInstance(4244, 933, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1425
      FastDateFormat.getDateTimeInstance((-1425), (-1425));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28_dup1()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -767
      FastDateFormat.getDateTimeInstance((-767), (-767), (TimeZone) null, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      int int0 = 189;
      TimeZone timeZone0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 189
      FastDateFormat.getDateTimeInstance(189, 189, (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -4994
      FastDateFormat.getDateTimeInstance((-4994), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1642
      FastDateFormat.getDateTimeInstance(0, 1642);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test647_dup1()  throws Throwable  {
    try {
      int int0 = 841;
      int int1 = 1006;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1006
      FastDateFormat.getDateTimeInstance(841, 1006);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92_dup1()  throws Throwable  {
    try {
      int int0 = 841;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1006
      FastDateFormat.getDateTimeInstance(841, 1006);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      int int0 = 60;
      Locale locale0 = Locale.GERMAN;
      Locale locale1 = Locale.FRANCE;
      String string0 = locale0.getDisplayCountry(locale1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 8
      FastDateFormat.getDateTimeInstance(60, 8, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1135()  throws Throwable  {
    try {
      int int0 = 1642;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1642
      FastDateFormat.getDateTimeInstance(0, 1642);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1107()  throws Throwable  {
    try {
      int int0 = 2078;
      int int1 = 0;
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone timeZone1 = TimeZone.getDefault();
      Locale locale0 = Locale.CHINA;
      String string0 = timeZone0.getDisplayName(locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2078
      FastDateFormat.getDateTimeInstance(2078, 0, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test521()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(705, "&EK?pZ 2");
      simpleTimeZone0.setRawOffset(705);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 705
      FastDateFormat.getDateTimeInstance((-1), 705, (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1153()  throws Throwable  {
    try {
      int int0 = 0;
      int int1 = 8;
      Locale locale0 = Locale.GERMAN;
      Locale locale1 = Locale.FRANCE;
      String string0 = locale1.getDisplayCountry(locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 8
      FastDateFormat.getDateTimeInstance(0, 8, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1122()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      String string0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -2515
      FastDateFormat.getDateTimeInstance(0, (-2515));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test351()  throws Throwable  {
    try {
      int int0 = 0;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 31
      FastDateFormat.getDateTimeInstance(31, 0, (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test226()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      String string0 = null;
      int int0 = 2263;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -2515
      FastDateFormat.getDateTimeInstance(0, (-2515));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88_dup2()  throws Throwable  {
    try {
      Locale locale0 = Locale.forLanguageTag("{m? .9-84uw");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1636
      FastDateFormat.getDateInstance(1636, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test56()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      long long0 = 0L;
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 0L;
      doubleArray0[1] = 3220.22720231372;
      doubleArray0[2] = 984.2099184;
      doubleArray0[3] = (double) 1;
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "org.apache.commons.lang.time.FastDateFormat$TimeZoneNameRule";
      stringArray0[2] = "ea*H!CsCFHlOZ";
      stringArray0[3] = "";
      stringArray0[4] = "org.apache.commons.lang.time.FastDateFormat$TextField";
      stringArray0[5] = "";
      String string0 = "vi|7?;EnBk";
      stringArray0[6] = "vi|7?;EnBk";
      stringArray0[7] = "hL6*VF+@LvL";
      stringArray0[8] = "_:NkS?p";
      ChoiceFormat choiceFormat0 = null;
      choiceFormat0 = new ChoiceFormat(doubleArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test26()  throws Throwable  {
    try {
      TimeZone timeZone0 = null;
      Locale locale0 = Locale.FRENCH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      String string0 = "h:2U'6FDn";
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("h:2U'6FDn");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1376
      FastDateFormat.getDateTimeInstance_original(3182, 1376);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int int0 = 0;
      int int1 = 0;
      String string0 = "";
      int int2 = 1;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "", 563, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test706()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(0, 31);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8()  throws Throwable  {
    try {
      int int0 = 31;
      Locale locale0 = Locale.forLanguageTag("4*2");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(31, 31, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) null);
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField", parsePosition0);
      fastDateFormat0.init();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 214
      FastDateFormat.getDateInstance(214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test90()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1279
      FastDateFormat.getDateInstance(1279, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      int int0 = 0;
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone timeZone1 = TimeZone.getDefault();
      Locale locale0 = Locale.CHINA;
      String string0 = timeZone0.getDisplayName(locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2078
      FastDateFormat.getDateTimeInstance(2078, 0, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test96()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      ZoneId zoneId0 = timeZone0.toZoneId();
      TimeZone timeZone1 = TimeZone.getTimeZone(zoneId0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1594
      FastDateFormat.getDateTimeInstance((-4350), 1594, timeZone1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test706()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(0, 31);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup1()  throws Throwable  {
    try {
      int int0 = 31;
      Locale locale0 = Locale.forLanguageTag("4*2");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(31, 31, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      int int0 = 0;
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone timeZone1 = TimeZone.getDefault();
      Locale locale0 = Locale.CHINA;
      String string0 = timeZone0.getDisplayName(locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2078
      FastDateFormat.getDateTimeInstance(2078, 0, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      ZoneId zoneId0 = timeZone0.toZoneId();
      TimeZone timeZone1 = TimeZone.getTimeZone(zoneId0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1594
      FastDateFormat.getDateTimeInstance((-4350), 1594, timeZone1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2346()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(3, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3833()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      FieldPosition fieldPosition0 = new FieldPosition(72);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -23
      FastDateFormat.getDateTimeInstance((-23), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2850()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      int int0 = 723;
      String string0 = "w yJ JPI^e$b2!";
      int int1 = 3600000;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3600000
      FastDateFormat.getDateTimeInstance(0, 3600000);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2817()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "w yJ JPI^e$b2!";
      int int0 = 3600000;
      Set<String> set0 = locale0.getUnicodeLocaleAttributes();
      int int1 = fastDateFormat0.hashCode();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, 3, 5789, 5789, 0);
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      StringBuffer stringBuffer1 = fastDateFormat0.format((Object) date0, stringBuffer0, fieldPosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3600000
      FastDateFormat.getDateTimeInstance(0, 3600000);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3826()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Locale locale1 = Locale.UK;
      Set<String> set0 = locale1.getUnicodeLocaleAttributes();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES;
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 90
      FastDateFormat.getDateTimeInstance(90, 0, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}