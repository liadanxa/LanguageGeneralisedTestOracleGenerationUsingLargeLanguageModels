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


public class PassingTests {

public void test70()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.JAPANESE;
      String string0 = locale0.getDisplayCountry((Locale) null);
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(3, (TimeZone) null, locale0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance();
      int int1 = (-959);
      int int2 = 810;
      String string1 = "^";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(1, "^");
      Object object0 = simpleTimeZone0.clone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal start month 406
      simpleTimeZone0.setStartRule(406, 5, 3195, 3195, true);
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

public void test62()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      Locale locale0 = Locale.JAPAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, locale0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, 3, 2, 0, 3600000, (-1));
      String string0 = fastDateFormat0.format((Calendar) mockGregorianCalendar0);
      Object object0 = fastDateFormat1.clone();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("", locale0);
      MockGregorianCalendar mockGregorianCalendar1 = new MockGregorianCalendar(timeZone0, locale0);
      Date date0 = mockGregorianCalendar1.getGregorianChange();
      int int0 = mockGregorianCalendar1.getWeeksInWeekYear();
      boolean boolean0 = timeZone0.observesDaylightTime();
      Locale locale1 = locale0.stripExtensions();
      StringBuffer stringBuffer0 = new StringBuffer("RaE8|x1usvLT");
      FieldPosition fieldPosition0 = new FieldPosition(0);
      fieldPosition0.setBeginIndex((-581));
      StringBuffer stringBuffer1 = mockSimpleDateFormat0.format(date0, stringBuffer0, fieldPosition0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: org.apache.commons.lang.time.FastDateFormat
      fastDateFormat1.format(object0, stringBuffer1, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1833()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -93
      FastDateFormat.getDateInstance_original((-93));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2388()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      boolean boolean0 = fastDateFormat2.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance_original(3);
      Locale locale1 = Locale.KOREAN;
      String string0 = locale0.getDisplayVariant(locale1);
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateInstance_original(0);
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 110
      FastDateFormat.getDateTimeInstance_original(0, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2297()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      int int0 = (-93);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -93
      FastDateFormat.getDateTimeInstance_original((-93), 0);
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

public void test1627()  throws Throwable  {
    try {
      int int0 = 3;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -93
      FastDateFormat.getDateInstance_original((-93));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1827()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0);
      TimeZone timeZone1 = fastDateFormat0.getTimeZone();
      Locale locale1 = fastDateFormat0.getLocale();
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      TimeZone timeZone2 = TimeZone.getDefault();
      Locale locale2 = Locale.JAPANESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, timeZone1, locale2);
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("Iz}+", locale1);
    }

public void test1689()  throws Throwable  {
    try {
      String string0 = "The validated array is empty";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-1840), "The validated array is empty", 0, 0, 0, 0, 0, 0, 1, (-1840));
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) simpleTimeZone0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -450
      FastDateFormat.getDateTimeInstance_original((-450), (-450));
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

public void test2168()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 3);
      int int0 = 0;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = Locale.FRANCE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal style: -177
      FastDateFormat.getTimeZoneDisplay(timeZone0, true, (-177), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1822()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      int int0 = (-93);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -93
      FastDateFormat.getDateInstance_original((-93));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2314()  throws Throwable  {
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
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -240
      FastDateFormat.getDateTimeInstance_original(0, (-240));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test738()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      NumberFormat numberFormat0 = NumberFormat.getInstance();
      String string0 = "H'\u6642'mm'\u5206'ss'\u79D2' z";
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("H'\u6642'mm'\u5206'ss'\u79D2' z");
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("The validated string is empty");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test616()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      NumberFormat numberFormat0 = NumberFormat.getInstance();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("H'\u6642'mm'\u5206'ss'\u79D2' z");
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("The validated string is empty");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test533()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      String string0 = "H:mm:ss z";
      int int0 = 2989;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone((-1), "H:mm:ss z", (-1), 1, 1472, 0, 0, 2989, 3, 1472, 3248);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test398()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      NumberFormat numberFormat0 = NumberFormat.getInstance();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("H'\u6642'mm'\u5206'ss'\u79D2' z");
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("The validated string is empty");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test315()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      String string0 = timeZone0.getDisplayName(false, 0);
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0);
      TimeZone timeZone1 = fastDateFormat0.getTimeZone();
      Locale locale1 = fastDateFormat0.getLocale();
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      StringBuffer stringBuffer0 = fastDateFormat0.applyRules(mockGregorianCalendar0, (StringBuffer) null);
      TimeZone timeZone2 = TimeZone.getDefault();
      Locale locale2 = Locale.JAPANESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, timeZone1, locale2);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("MMMM d, yyyy");
      DateFormat dateFormat0 = DateFormat.getTimeInstance();
      Date date0 = mockSimpleDateFormat0.get2DigitYearStart();
      String string1 = fastDateFormat2.format(date0);
      String string2 = fastDateFormat0.format(date0);
      fastDateFormat2.init();
      FastDateFormat fastDateFormat3 = FastDateFormat.getInstance();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 624
      FastDateFormat.getTimeInstance(624, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.GERMANY;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      MockGregorianCalendar.from((ZonedDateTime) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0);
      MockDate mockDate1 = new MockDate((-1), 0, 3879, 0, 3879, 0);
      boolean boolean0 = mockDate1.after(mockDate0);
      boolean boolean1 = mockDate1.before(mockDate0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // no message in exception (getMessage() returned null)
      MockDate.parse(";~dd]SxwO");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      String string0 = timeZone0.getDisplayName(false, 0);
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0);
      TimeZone timeZone1 = fastDateFormat0.getTimeZone();
      Locale locale1 = fastDateFormat0.getLocale();
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      String string1 = fastDateFormat1.toString();
      fastDateFormat1.init();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(3, timeZone0);
      String string2 = locale0.getDisplayVariant((Locale) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      fastDateFormat2.parseToken("", (int[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52()  throws Throwable  {
    try {
      Locale locale0 = Locale.FRANCE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", locale0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedHashSet<Locale> linkedHashSet0 = new LinkedHashSet<Locale>();
      boolean boolean0 = linkedHashSet0.add(locale0);
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedHashSet0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(1, (TimeZone) simpleTimeZone0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal start day 779
      simpleTimeZone0.setStartRule(2, 779, 0, 0, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      int int1 = 6;
      String string0 = null;
      ParsePosition parsePosition0 = new ParsePosition(3);
      parsePosition0.setErrorIndex((-5793));
      Object object0 = fastDateFormat0.parseObject((String) null, parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 6
      FastDateFormat.getDateInstance_original(6);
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

public void test1938()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, (Locale) null);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      // Declared exception: java.text.ParseException
      // Unparseable date: \"UW\"
      mockSimpleDateFormat0.parse("UW");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1510()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone.setDefault(timeZone0);
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("", timeZone0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(1, timeZone0);
      int int0 = 12;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      timeZone0.getDisplayName(false, 0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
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

public void test1158()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      String string1 = fastDateFormat1.format(5L);
      Locale locale1 = new Locale("", "jXifaOQk(#?:pC7)", "dHIRZ;");
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(2, "Thursday, January 1, 1970");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal style: 2
      simpleTimeZone0.getDisplayName(true, 2, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1970()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      String string1 = fastDateFormat1.format(5L);
      int int0 = (-16);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-16), "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Ill-formed Unicode locale key: -6`(2:Pq4%2d:z
      locale0.getUnicodeLocaleType("-6`(2:Pq4%2d:z");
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

public void test2002()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      MockDate mockDate0 = new MockDate();
      String string0 = fastDateFormat0.format((Date) mockDate0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      Locale locale0 = Locale.KOREAN;
      Locale locale1 = locale0.stripExtensions();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0);
      TimeZone timeZone0 = TimeZone.getTimeZone("Friday, February 14, 2014");
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("", timeZone0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(3, locale0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: r
      FastDateFormat.getInstance("Friday, February 14, 2014", timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1856()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      MockDate mockDate0 = new MockDate();
      String string0 = fastDateFormat0.format((Date) mockDate0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      Locale locale0 = Locale.KOREAN;
      Locale locale1 = locale0.stripExtensions();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0);
      TimeZone timeZone0 = TimeZone.getTimeZone("Friday, February 14, 2014");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 101
      FastDateFormat.getDateTimeInstance_original(0, 101);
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

public void test1554()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.toString();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      int int0 = (-1);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
      NumberFormat numberFormat0 = NumberFormat.getCurrencyInstance();
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("FastDateFormat[yyyy'\uB144' M'\uC6D4' d'\uC77C' EEEE a h'\uC2DC' mm'\uBD84' ss'\uCD08' z]");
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

public void test50()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      fastDateFormat0.init();
      Locale locale0 = Locale.JAPAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("", locale0);
      StringWriter stringWriter0 = new StringWriter();
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Date
      mockSimpleDateFormat0.format((Object) null, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26_dup1()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      Object object0 = new Object();
      int int0 = 0;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      TimeZone.getTimeZone((ZoneId) null);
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

public void test78_dup1()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "[Defects4J_BugReport_Violation]");
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) simpleTimeZone0);
      SimpleTimeZone simpleTimeZone1 = null;
      simpleTimeZone1 = new SimpleTimeZone(0, "[Defects4J_BugReport_Violation]", (-4725), 0, 0, 2, 3604, (-415), 58, 122, 15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      Locale locale0 = Locale.GERMANY;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("org.apache.commons.lang.time.FastDateFormat$TwelveHourField");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test406()  throws Throwable  {
    try {
      int int0 = 1;
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, (TimeZone) null);
      Locale locale0 = Locale.US;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      Locale locale1 = Locale.UK;
      LinkedList<String> linkedList1 = new LinkedList<String>();
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) linkedList1, locale_FilteringMode0);
      String string0 = locale0.getDisplayVariant(locale1);
      List<Locale> list1 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) null, locale_FilteringMode0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      FastDateFormat.getTimeZoneDisplay((TimeZone) null, true, 2896, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test921()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      // Undeclared exception: java.lang.NullPointerException
      // offsetId
      ZoneOffset.of((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test612()  throws Throwable  {
    try {
      int int0 = 0;
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) null);
      MockGregorianCalendar mockGregorianCalendar0 = null;
      mockGregorianCalendar0 = new MockGregorianCalendar((TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test847()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      Locale locale0 = Locale.CHINESE;
      DateFormat dateFormat0 = DateFormat.getDateInstance(1, locale0);
      ParsePosition parsePosition0 = new ParsePosition(77);
      Date date0 = mockSimpleDateFormat0.parse("VAZ3\"Fn^D", parsePosition0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat0.format((Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test296()  throws Throwable  {
    try {
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) null);
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField", parsePosition0);
      fastDateFormat0.init();
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "qc&oCHFbE1EI/H", (-1544), 2, 91, 2, (-3165), 77, 3, 3, 0, 3, 1179);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test142()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.CANADA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, locale0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      StringBuffer stringBuffer0 = new StringBuffer("");
      StringBuffer stringBuffer1 = fastDateFormat0.format((Calendar) mockGregorianCalendar0, stringBuffer0);
      TimeZone timeZone1 = fastDateFormat0.getTimeZone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 982
      FastDateFormat.getDateInstance_original(982);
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

public void test3717()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", locale0);
      String string0 = "\"6NEo(9";
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(3);
      ParsePosition parsePosition0 = new ParsePosition(0);
      parsePosition0.setErrorIndex((-3782));
      parsePosition0.setIndex(105);
      parsePosition0.setErrorIndex(3);
      Object object0 = fastDateFormat0.parseObject("\"6NEo(9", parsePosition0);
      Locale locale1 = Locale.forLanguageTag("|k4Y8?gO5<4mI3k");
      String string1 = fastDateFormat1.format((-607L));
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("$", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(2, 0, timeZone0, locale2);
      Instant instant0 = MockInstant.now();
      Date date0 = Date.from(instant0);
      String string2 = fastDateFormat4.format(date0);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "$", 0, 1000, 1, 3, (-3115), 3, 0, 1);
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

public void test3316()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 97
      FastDateFormat.getDateTimeInstance(97, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2082()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "w yJ JPI^e$b2!";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3600000
      FastDateFormat.getDateTimeInstance(0, 3600000);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3663()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0);
      FieldPosition fieldPosition0 = new FieldPosition((-4137));
      ParsePosition parsePosition0 = new ParsePosition(3);
      Object object0 = fastDateFormat1.parseObject("w ye JP^e$b2!", parsePosition0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat0.format((Object) null, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1408()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Locale.LanguageRange locale_LanguageRange0 = linkedList0.pollLast();
      Locale locale0 = Locale.KOREAN;
      Set<String> set0 = locale0.getUnicodeLocaleKeys();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0);
      int int0 = 90;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 90
      FastDateFormat.getDateTimeInstance(3, 90, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3516()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      Locale locale0 = Locale.GERMAN;
      String string0 = locale0.getDisplayCountry();
      boolean boolean0 = locale0.hasExtensions();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(2, (-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2811()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "w yJ JPI^e$b2!";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -643
      FastDateFormat.getDateTimeInstance((-3763), (-643));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2733()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "?E";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 3600000
      FastDateFormat.getDateTimeInstance(3600000, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3885()  throws Throwable  {
    try {
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "?E";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 3600000
      FastDateFormat.getDateTimeInstance(3600000, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2884()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(1, 2);
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat1.parseObject("org.apache.commons.lang.Validate");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2612()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", locale0);
      String string0 = "\"6NEo(9";
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(3);
      ParsePosition parsePosition0 = new ParsePosition(0);
      parsePosition0.setErrorIndex((-3782));
      parsePosition0.setErrorIndex(3);
      Object object0 = fastDateFormat0.parseObject("\"6NEo(9", parsePosition0);
      Locale locale1 = Locale.forLanguageTag("|k4Y8?gO5<4mI3k");
      String string1 = fastDateFormat1.format((-607L));
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("$", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(2, 0, timeZone0, locale2);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "$", 0, 1000, 1, 3, (-3115), 3, 0, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1947()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = fastDateFormat0.toString();
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateTimeInstance(40, 2, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1820()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2254
      FastDateFormat.getDateInstance_original(2254);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test415()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.ITALIAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(3, locale0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      DecimalFormat decimalFormat0 = null;
      decimalFormat0 = new DecimalFormat("No date pattern for locale: ", (DecimalFormatSymbols) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test308()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = "QU+;GU";
      ParsePosition parsePosition0 = new ParsePosition(40);
      parsePosition0.setIndex(3);
      TimeZone timeZone0 = null;
      parsePosition0.setIndex(0);
      Object object0 = fastDateFormat0.parseObject("QU+;GU", parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2049
      FastDateFormat.getDateTimeInstance_original((-2049), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      FieldPosition fieldPosition0 = new FieldPosition(65);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: java.util.Locale
      fastDateFormat0.format((Object) locale0, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, timeZone0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      fastDateFormat0.parseObject("", (ParsePosition) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      int[] intArray0 = new int[4];
      intArray0[0] = (-1586);
      intArray0[1] = 1032;
      intArray0[2] = 0;
      intArray0[3] = 1;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1586
      fastDateFormat0.parseToken("d3|m22erwh}o4$", intArray0);
    }

public void test2746()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 185
      FastDateFormat.getDateTimeInstance(185, 3, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2359()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(2);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1);
      int int0 = 0;
      Locale locale1 = Locale.ENGLISH;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      int int1 = mockGregorianCalendar0.getWeekYear();
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      FastDateFormat fastDateFormat3 = FastDateFormat.getInstance("", locale1);
      String string0 = fastDateFormat3.format(date0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1162
      FastDateFormat.getDateTimeInstance_original(1162, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1760()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      String string0 = fastDateFormat0.parseToken("EEE, MMMM d, yyyy h:mm:ss a z", intArray0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1);
      TimeZone timeZone0 = TimeZone.getTimeZone("EEE, MMMM d, yyyy h:mm:ss a z");
      MockDate mockDate0 = new MockDate(2);
      boolean boolean0 = timeZone0.inDaylightTime(mockDate0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("HH:mm' Uhr 'z", timeZone0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 2);
      int int0 = fastDateFormat2.getMaxLengthEstimate();
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getTimeInstance((-1), (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1682()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[2] = 1;
      String string0 = fastDateFormat0.parseToken("EEEE, MMMM d, yyyy h:mm:ss a z", intArray0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1);
      TimeZone timeZone0 = TimeZone.getTimeZone("EEEE, MMMM d, yyyy h:mm:ss a z");
      MockDate mockDate0 = new MockDate(2);
      boolean boolean0 = timeZone0.inDaylightTime(mockDate0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("HH:mm' Uhr 'z", timeZone0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 3);
      int int0 = fastDateFormat2.getMaxLengthEstimate();
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getTimeInstance((-1), (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2390()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      Object object0 = locale0.clone();
      int int0 = fastDateFormat0.getMaxLengthEstimate();
      Locale locale1 = fastDateFormat0.getLocale();
      Locale locale2 = Locale.ROOT;
      String string0 = locale0.toLanguageTag();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1850
      FastDateFormat.getDateTimeInstance((-1850), 2, locale2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2474()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      boolean boolean0 = fastDateFormat0.equals((Object) null);
      Locale locale0 = Locale.ENGLISH;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      int int0 = mockGregorianCalendar0.getWeeksInWeekYear();
      int int1 = mockGregorianCalendar0.getWeekYear();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 13
      FastDateFormat.getDateTimeInstance(2, 13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2229()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance_original(1);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      FastDateFormat fastDateFormat4 = FastDateFormat.getInstance();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, 0, 1);
      String string0 = ")a8_%$+O7V%";
      ChoiceFormat choiceFormat0 = new ChoiceFormat(")a8_%$+O7V%");
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat3.parseObject(")a8_%$+O7V%");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1738()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, (-8), 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 145
      FastDateFormat.getDateTimeInstance(3186, 145);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2643()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      TimeZone.getTimeZone((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2586()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      Object object0 = locale0.clone();
      int int0 = fastDateFormat0.getMaxLengthEstimate();
      Locale locale1 = fastDateFormat0.getLocale();
      Locale locale2 = Locale.ROOT;
      String string0 = locale0.toLanguageTag();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 20
      FastDateFormat.getDateTimeInstance(20, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2331()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(2);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1);
      Object object0 = fastDateFormat0.clone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1244
      FastDateFormat.getDateTimeInstance((-1244), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2260()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      boolean boolean0 = fastDateFormat0.equals((Object) null);
      Locale locale0 = Locale.JAPAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 11
      FastDateFormat.getDateTimeInstance((-1919), 11, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2857()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      boolean boolean0 = fastDateFormat0.equals((Object) null);
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 101
      FastDateFormat.getDateTimeInstance(1, 101);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1662()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1092
      FastDateFormat.getTimeInstance(1092, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1483()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1092
      FastDateFormat.getTimeInstance(1092, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1469()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[3] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      TimeZone timeZone0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -762
      FastDateFormat.getDateTimeInstance((-762), 3, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1468()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      String string0 = fastDateFormat0.parseToken("EEEE, MMMM d, yyyy h:mm:ss a z", intArray0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1);
      TimeZone timeZone0 = TimeZone.getTimeZone("EEEE, MMMM d, yyyy h:mm:ss a z");
      MockDate mockDate0 = new MockDate(2);
      boolean boolean0 = timeZone0.inDaylightTime(mockDate0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("HH:mm' Uhr 'z", timeZone0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 3);
      int int0 = fastDateFormat2.getMaxLengthEstimate();
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getTimeInstance((-1), (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1018()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      String string0 = "";
      String string1 = "";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      Locale locale0 = Locale.TAIWAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", (TimeZone) simpleTimeZone0, locale0);
      Locale locale1 = fastDateFormat0.getLocale();
      String string2 = locale0.toLanguageTag();
      int int0 = fastDateFormat1.getMaxLengthEstimate();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance_original(1, 1);
      ZoneOffset zoneOffset0 = ZoneOffset.MIN;
      ZoneId zoneId0 = zoneOffset0.normalized();
      ZoneId zoneId1 = zoneId0.normalized();
      TimeZone timeZone0 = TimeZone.getTimeZone(zoneId0);
      Locale locale2 = locale1.stripExtensions();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale2);
      DecimalFormat decimalFormat0 = new DecimalFormat();
      TimeZone timeZone1 = TimeZone.getDefault();
      FastDateFormat fastDateFormat4 = FastDateFormat.getTimeInstance(0, timeZone1);
      Calendar calendar0 = MockCalendar.getInstance();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "");
      StringBuffer stringBuffer1 = fastDateFormat4.format(calendar0, stringBuffer0);
      Format.Field format_Field0 = null;
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      StringBuffer stringBuffer2 = decimalFormat0.format((long) 0, stringBuffer1, fieldPosition0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringBuffer0.insert(251, 'O');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test981()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      String string0 = "";
      int[] intArray0 = new int[6];
      intArray0[4] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[4] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1, (TimeZone) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3904
      FastDateFormat.getDateTimeInstance_original(0, 3904);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test978()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, 0, 1);
      String string0 = ")a8_%$+O7V%";
      ChoiceFormat choiceFormat0 = new ChoiceFormat(")a8_%$+O7V%");
      StringBuffer stringBuffer0 = new StringBuffer(1);
      int int0 = 0;
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("", parsePosition0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 2035);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Number
      choiceFormat0.format((Object) mockGregorianCalendar0, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test381()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat0.parsePattern();
      Locale locale0 = Locale.ITALIAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1, (TimeZone) null, locale0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-288), 1, 1, 2, 2);
      ChoiceFormat choiceFormat0 = new ChoiceFormat("");
      int int0 = 1;
      StringBuffer stringBuffer0 = new StringBuffer(1);
      ParsePosition parsePosition0 = new ParsePosition(0);
      FastDateFormat fastDateFormat2 = new FastDateFormat("", (TimeZone) null, locale0);
      Object object0 = fastDateFormat2.parseObject("&R?", parsePosition0);
      Format.Field format_Field0 = null;
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 1315);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("");
      // Declared exception: java.text.ParseException
      // Unparseable date: \"&R?\"
      mockSimpleDateFormat0.parse("&R?");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test366()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      String string0 = "";
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[4] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1, (TimeZone) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3904
      FastDateFormat.getDateTimeInstance_original(2, 3904);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90_dup2()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, 0, 1);
      ChoiceFormat choiceFormat0 = new ChoiceFormat(")a8_%$+O7V%");
      StringBuffer stringBuffer0 = new StringBuffer(1);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("", parsePosition0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 2035);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Number
      choiceFormat0.format((Object) mockGregorianCalendar0, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      String string0 = "";
      String string1 = "";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      Locale locale0 = Locale.TAIWAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", (TimeZone) simpleTimeZone0, locale0);
      Locale locale1 = fastDateFormat0.getLocale();
      String string2 = locale0.toLanguageTag();
      int int0 = fastDateFormat1.getMaxLengthEstimate();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, (TimeZone) simpleTimeZone0);
      ZoneOffset zoneOffset0 = ZoneOffset.MIN;
      ZoneId zoneId0 = zoneOffset0.normalized();
      ZoneId zoneId1 = zoneId0.normalized();
      TimeZone timeZone0 = TimeZone.getTimeZone(zoneId0);
      Locale locale2 = locale1.stripExtensions();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale2);
      DecimalFormat decimalFormat0 = new DecimalFormat();
      TimeZone timeZone1 = TimeZone.getDefault();
      FastDateFormat fastDateFormat4 = FastDateFormat.getTimeInstance(0, timeZone1);
      Calendar calendar0 = MockCalendar.getInstance();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "");
      StringBuffer stringBuffer1 = fastDateFormat4.format(calendar0, stringBuffer0);
      Format.Field format_Field0 = null;
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      StringBuffer stringBuffer2 = decimalFormat0.format((long) 0, stringBuffer1, fieldPosition0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringBuffer0.insert(251, 'O');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      String string0 = "";
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[3] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -762
      FastDateFormat.getDateTimeInstance((-762), 3, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test100()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      int[] intArray0 = new int[2];
      intArray0[0] = 3;
      intArray0[1] = 2;
      String string0 = fastDateFormat0.parseToken("l^g5EMS", intArray0);
      String string1 = "Gn";
      Locale locale0 = new Locale("", "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: n
      FastDateFormat.getInstance("Gn", locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test80()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1);
      MockDate mockDate0 = new MockDate(1);
      String string0 = "Unknown class: ";
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      DateFormatSymbols dateFormatSymbols0 = DateFormatSymbols.getInstance(locale0);
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("Unknown class: ", dateFormatSymbols0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22_dup1()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      TimeZone timeZone0 = fastDateFormat0.getTimeZone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(3);
      Locale locale0 = Locale.ROOT;
      String string0 = locale0.getDisplayLanguage();
      boolean boolean0 = locale0.hasExtensions();
      FastDateFormat fastDateFormat2 = FastDateFormat.getTimeInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -637
      FastDateFormat.getDateTimeInstance(0, (-637), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10_dup2()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = "";
      ParsePosition parsePosition0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      fastDateFormat0.parseObject("", (ParsePosition) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}