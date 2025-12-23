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

public void test72()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.CHINA;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("E\"[", locale0);
      String string0 = "+gS4(5=)m";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-1327), "+gS4(5=)m");
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (TimeZone) simpleTimeZone0);
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("E\"[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      Locale locale0 = new Locale("<y7BEk");
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (TimeZone) null, locale0);
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols(locale0);
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("kILD8=i_", dateFormatSymbols0);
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

public void test2344()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALIAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      Object object0 = fastDateFormat0.clone();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(108, "_mhx?qV$");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2256
      FastDateFormat.getDateInstance((-2256), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int[] intArray0 = new int[8];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 3;
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = 0;
      intArray0[6] = 2;
      intArray0[7] = 0;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2
      fastDateFormat0.parseToken("", intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1300()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField");
      String string0 = simpleTimeZone0.getDisplayName();
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, (TimeZone) simpleTimeZone0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0);
      Object object0 = fastDateFormat1.clone();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(simpleTimeZone0);
      NumberFormat numberFormat0 = NumberFormat.getCurrencyInstance();
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField");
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

public void test245()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField");
      String string0 = simpleTimeZone0.getDisplayName();
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, (TimeZone) simpleTimeZone0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(simpleTimeZone0);
      NumberFormat numberFormat0 = NumberFormat.getCurrencyInstance();
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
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
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5567
      FastDateFormat.getDateInstance(5567, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.FRENCH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      int int0 = 117;
      String string0 = "Ga$q-GNZ30lsJ)'a,C";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(3668, "Ga$q-GNZ30lsJ)'a,C");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal end day 1342
      simpleTimeZone0.setEndRule(0, 1342, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70()  throws Throwable  {
    try {
      Locale locale0 = Locale.FRANCE;
      String string0 = locale0.getDisplayScript();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      TimeZone timeZone0 = TimeZone.getTimeZone("~1j$%}ve/FnW");
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      boolean boolean0 = locale0.hasExtensions();
      TimeZone timeZone1 = TimeZone.getDefault();
      int[] intArray0 = new int[1];
      intArray0[0] = 0;
      String string1 = timeZone0.getDisplayName();
      String string2 = fastDateFormat0.parseToken("/<LM>v|edz(q1S", intArray0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat0.parseObject("", parsePosition0);
      mockGregorianCalendar0.setFirstDayOfWeek(0);
      StringBuffer stringBuffer0 = null;
      stringBuffer0 = new StringBuffer((String) null);
    }

public void test14()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(791, 1);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, (-592));
      String string0 = fastDateFormat0.toString();
      Locale locale0 = fastDateFormat1.getLocale();
      String string1 = "";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(3, "", 5, 1, 0, 1, 0, 2, 2, 791, 3);
      Calendar calendar0 = MockCalendar.getInstance((TimeZone) simpleTimeZone0, locale0);
      DecimalFormatSymbols decimalFormatSymbols0 = new DecimalFormatSymbols(locale0);
      DecimalFormat decimalFormat0 = new DecimalFormat(string1, decimalFormatSymbols0);
      long long0 = (-181L);
      StringBuffer stringBuffer0 = null;
      Format.Field format_Field0 = null;
      int int0 = (-2572);
      FieldPosition fieldPosition0 = new FieldPosition(format_Field0, int0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      decimalFormat0.format(long0, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3010()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      String string2 = "g^su+tlP|6GI";
      int int0 = 901;
      SimpleTimeZone simpleTimeZone1 = new SimpleTimeZone(94, "English");
      String string3 = "";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -346
      FastDateFormat.getDateInstance((-346));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2337()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat0.parseObject("English", parsePosition0);
      String string1 = "g^su+tlP|6GI";
      String string2 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      String string3 = "M#6";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2950()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat0.parseObject("English", parsePosition0);
      String string1 = "g^su+tlP|6GI";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3361()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "g^su+tlP|6GI";
      String string2 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test647()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      MockDate mockDate0 = new MockDate(3, 1, (-1686), 0, 0, Integer.MIN_VALUE);
      String string0 = fastDateFormat0.format((Date) mockDate0);
      fastDateFormat0.init();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      // Undeclared exception: java.time.DateTimeException
      // Invalid ID for region-based ZoneId, invalid format: Monday, May 31, 1830 8:45:52 PM GMT
      ZoneId.of("Monday, May 31, 1830 8:45:52 PM GMT");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1285()  throws Throwable  {
    try {
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0);
      Locale locale0 = Locale.KOREAN;
      Calendar calendar0 = MockCalendar.getInstance(locale0);
      StringBuffer stringBuffer0 = null;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      char char0 = '7';
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 12
      FastDateFormat.getDateInstance_original(12);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4265()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "d MMM yyyy HH:mm:ss";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2124()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(1);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(3, 1);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 3);
      ZoneOffset zoneOffset0 = ZoneOffset.MAX;
      ZoneRules zoneRules0 = zoneOffset0.getRules();
      ZoneRules zoneRules1 = zoneOffset0.getRules();
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      int int0 = fastDateFormat1.hashCode();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -5129
      FastDateFormat.getDateTimeInstance_original(0, (-5129));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2007()  throws Throwable  {
    try {
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0);
      Locale locale0 = Locale.KOREAN;
      Calendar calendar0 = MockCalendar.getInstance(locale0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      char char0 = '7';
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 12
      FastDateFormat.getDateInstance_original(12);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1102()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      List list0 = fastDateFormat0.parsePattern();
      MockDate mockDate0 = new MockDate(0, 0, 0);
      String string0 = fastDateFormat0.format((Date) mockDate0);
      fastDateFormat0.init();
      fastDateFormat0.init();
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(3, "C;%9nnF", (-1), 0, 325, (-1), Integer.MIN_VALUE, 1, 3, (-196), 662, (-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test616()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.KOREAN;
      Calendar calendar0 = MockCalendar.getInstance(locale0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      String string0 = locale0.getExtension('n');
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 2, timeZone0, locale0);
      LinkedHashSet<Locale> linkedHashSet0 = new LinkedHashSet<Locale>();
      int int0 = calendar0.getWeeksInWeekYear();
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedHashSet0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      fastDateFormat0.format((long) 5, (StringBuffer) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test491()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      List list0 = fastDateFormat0.parsePattern();
      MockDate mockDate0 = new MockDate(0, 0, 0);
      String string0 = fastDateFormat0.format((Date) mockDate0);
      fastDateFormat0.init();
      fastDateFormat0.init();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      // Undeclared exception: java.time.DateTimeException
      // Invalid ID for region-based ZoneId, invalid format: Sunday, December 31, 1899 12:00:00 AM GMT
      ZoneId.of("Sunday, December 31, 1899 12:00:00 AM GMT");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      List list0 = fastDateFormat0.parsePattern();
      MockDate mockDate0 = new MockDate(3, 1, (-1686), 0, 0, Integer.MIN_VALUE);
      String string0 = fastDateFormat0.format((Date) mockDate0);
      fastDateFormat0.init();
      fastDateFormat0.init();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(0);
      // Undeclared exception: java.time.DateTimeException
      // Invalid ID for region-based ZoneId, invalid format: Monday, May 31, 1830 8:45:52 PM GMT
      ZoneId.of("Monday, May 31, 1830 8:45:52 PM GMT");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0);
      Locale locale0 = Locale.KOREAN;
      Calendar calendar0 = MockCalendar.getInstance(locale0);
      StringBuffer stringBuffer0 = null;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Ill-formed extension key: 7
      locale0.getExtension('7');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5221()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(2, 0);
      Object object0 = new Object();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(1, " at index: ");
      Locale locale0 = new Locale("uP%v");
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, (TimeZone) simpleTimeZone0, locale0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(simpleTimeZone0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "uP%v");
      StringBuffer stringBuffer1 = fastDateFormat2.format((Calendar) mockGregorianCalendar0, stringBuffer0);
      MockDate mockDate0 = new MockDate(0, 1, 2, 1, 3, (-1237));
      boolean boolean0 = simpleTimeZone0.inDaylightTime(mockDate0);
      StringBuffer stringBuffer2 = fastDateFormat2.applyRules(mockGregorianCalendar0, stringBuffer1);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 1999);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: java.lang.Object
      fastDateFormat1.format(object0, stringBuffer2, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4289()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(2, 3);
      int int0 = 91;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(2, "VSw'B#4V ", 91, 117, 1, 0, 3, (-1717), 117, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3790()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      Set<Character> set0 = locale0.getExtensionKeys();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1, timeZone0, locale0);
      boolean boolean0 = fastDateFormat0.equals(set0);
      Calendar calendar0 = MockCalendar.getInstance(locale0);
      String string0 = null;
      DecimalFormat decimalFormat0 = null;
      decimalFormat0 = new DecimalFormat((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1970_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      Set<Character> set0 = locale0.getExtensionKeys();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      boolean boolean0 = fastDateFormat0.equals(set0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -627
      FastDateFormat.getTimeInstance((-627), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1479()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.UK;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1);
      Locale locale1 = Locale.CANADA_FRENCH;
      Locale locale2 = Locale.ITALY;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 57
      FastDateFormat.getDateInstance(57, locale2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62_dup1()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.ROOT;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0);
      char[] charArray0 = new char[3];
      charArray0[0] = 'Z';
      charArray0[1] = 'j';
      charArray0[2] = 'B';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      CharBuffer charBuffer1 = CharBuffer.wrap((CharSequence) charBuffer0);
      // Undeclared exception: java.time.format.DateTimeParseException
      // Text 'ZjB' could not be parsed at index 0
      MockZonedDateTime.parse((CharSequence) charBuffer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test815()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      String string0 = fastDateFormat0.getPattern();
      Locale locale0 = Locale.TAIWAN;
      boolean boolean0 = locale0.hasExtensions();
      String string1 = locale0.getDisplayScript((Locale) null);
      String[] stringArray0 = Locale.getISOCountries();
      Locale.setDefault(locale0);
      Object object0 = locale0.clone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("M/d/yy h:mm a", locale0);
      int int0 = 0;
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(1, 0, (TimeZone) null);
      int int1 = fastDateFormat0.getMaxLengthEstimate();
      String string2 = "UUma4i4:Z#8R";
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      FastDateFormat.getTimeZoneDisplay((TimeZone) null, false, 0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test183()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int int0 = 0;
      int int1 = (-1);
      String string0 = "";
      int int2 = 1;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "", 563, 0, (-1), 1, 0, 0, (-1), 0, 0, 1, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1022()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      Locale locale0 = Locale.CHINA;
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1, (TimeZone) null, locale0);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(660, "No date time pattern for locale: ", 3, 1, 1, 1345, 60000, (-1350), 3, 93);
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

public void test514()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      String string0 = fastDateFormat0.getPattern();
      Locale locale0 = Locale.TAIWAN;
      boolean boolean0 = locale0.hasExtensions();
      String string1 = locale0.getDisplayScript((Locale) null);
      String[] stringArray0 = Locale.getISOCountries();
      Locale.setDefault(locale0);
      Object object0 = locale0.clone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("M/d/yy h:mm a", locale0);
      int int0 = 0;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(1, 0, (TimeZone) null);
      int int1 = fastDateFormat0.getMaxLengthEstimate();
      String string2 = "UUma4i4:Z#8R";
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      FastDateFormat.getTimeZoneDisplay((TimeZone) null, false, 0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup1()  throws Throwable  {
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

public void test3649()  throws Throwable  {
    try {
      StringBuffer stringBuffer0 = new StringBuffer();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 1);
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2334
      FastDateFormat.getDateInstance(2334, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3433()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALY;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateInstance(95);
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

public void test2017()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      ParsePosition parsePosition0 = new ParsePosition((-2480));
      ParsePosition parsePosition1 = new ParsePosition(0);
      parsePosition1.setErrorIndex(2);
      parsePosition1.setIndex(94);
      parsePosition1.setIndex(1);
      Object object0 = fastDateFormat0.parseObject("+LA/", parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 79
      FastDateFormat.getDateTimeInstance_original(68, 79);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1913()  throws Throwable  {
    try {
      Locale locale0 = Locale.ROOT;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int[] intArray0 = new int[8];
      intArray0[0] = 95;
      intArray0[1] = (-1586);
      intArray0[2] = 1;
      intArray0[3] = 0;
      intArray0[4] = 2;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 95
      fastDateFormat0.parseToken("d3|m22erwh}o4$", intArray0);
    }

public void test1099()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      ParsePosition parsePosition0 = new ParsePosition((-2480));
      ParsePosition parsePosition1 = new ParsePosition(0);
      parsePosition1.setIndex(94);
      TimeZone timeZone0 = null;
      parsePosition1.setIndex(1);
      Object object0 = fastDateFormat0.parseObject("+LA/", parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 79
      FastDateFormat.getDateTimeInstance_original(103, 79);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test152_dup1()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.ENGLISH;
      Locale locale1 = Locale.US;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Charset charset0 = Charset.defaultCharset();
      Set<String> set0 = charset0.aliases();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      Charset charset1 = Charset.defaultCharset();
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0);
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES;
      List<String> list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode1);
      String string0 = locale0.getDisplayVariant(locale1);
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      MockDate mockDate0 = null;
      mockDate0 = new MockDate("org.apache.commons.lang.time.FastDateFormat$TextField");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96_dup1()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.ENGLISH;
      Locale locale1 = Locale.US;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Charset charset0 = Charset.defaultCharset();
      Set<String> set0 = charset0.aliases();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0);
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES;
      List<String> list1 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) list0, locale_FilteringMode1);
      String string0 = locale0.getDisplayVariant(locale1);
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      MockDate mockDate0 = null;
      mockDate0 = new MockDate("org.apache.commons.lang.time.FastDateFormat$TextField");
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

public void test640()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      TimeZone timeZone0 = TimeZone.getDefault();
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(701, "", 13, 118, 3765, 2, (-1), (-1735), 13, 2209, 2, (-4967), 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test382()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ITALIAN;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: X
      FastDateFormat.getInstance("Xo}", timeZone0, locale0);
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

public void test84()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      TimeZone timeZone0 = fastDateFormat0.getTimeZone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(1);
      char[] charArray0 = new char[6];
      charArray0[0] = 'O';
      charArray0[1] = '\'';
      charArray0[2] = 'T';
      charArray0[3] = 'u';
      charArray0[4] = 'p';
      charArray0[5] = 'L';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0, 1, 0);
      // Undeclared exception: java.time.format.DateTimeParseException
      // Text '' could not be parsed at index 0
      MockZonedDateTime.parse((CharSequence) charBuffer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58_dup2()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(1, 1);
      TimeZone timeZone0 = null;
      Locale locale0 = new Locale("", "}52-dVt#f'", "");
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 2, (TimeZone) null, locale0);
      Object object0 = locale0.clone();
      int int0 = 352;
      MockDate mockDate0 = new MockDate(0, 1, 352, 3, 2899, 123);
      StringBuffer stringBuffer0 = new StringBuffer();
      Format.Field format_Field0 = null;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // start 3, end 2, s.length() 10
      stringBuffer0.append((CharSequence) "}

public void test5843()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0);
      String string0 = fastDateFormat0.getPattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0);
      String string1 = fastDateFormat1.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale1 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, (Locale) null);
      Locale locale2 = Locale.FRANCE;
      Locale locale3 = Locale.forLanguageTag("ahh'\u65F6'mm'\u5206'ss'\u79D2' z");
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale3);
      Object object0 = fastDateFormat0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat2.format((Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5749()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (Locale) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 695
      FastDateFormat.getDateInstance(695);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5233()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2469
      FastDateFormat.getDateInstance(2469);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3645()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      String string0 = fastDateFormat0.getPattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0);
      String string1 = fastDateFormat1.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 31
      FastDateFormat.getDateInstance(31);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4087()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0);
      String string0 = fastDateFormat0.getPattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0);
      String string1 = fastDateFormat1.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale1 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, (Locale) null);
      Locale locale2 = Locale.FRANCE;
      int int0 = (-1893);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(1);
      Object object0 = fastDateFormat3.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat2.format((Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2304()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (Locale) null);
      String string0 = "k_ch?m`KS2";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 695
      FastDateFormat.getDateInstance(695);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5368()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0);
      String string0 = fastDateFormat0.getPattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0);
      String string1 = fastDateFormat1.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale1 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1, timeZone0, (Locale) null);
      Locale locale2 = Locale.FRANCE;
      int int0 = (-1893);
      Locale locale3 = Locale.forLanguageTag("ahh'\u65F6'mm'\u5206'ss'\u79D2' z");
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale3);
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateInstance(1);
      Object object0 = fastDateFormat4.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat2.format((Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1310()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-12), 1, 2);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3);
      ChoiceFormat choiceFormat0 = new ChoiceFormat("");
      Object object0 = fastDateFormat0.clone();
      StringBuffer stringBuffer0 = new StringBuffer();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      String string0 = fastDateFormat0.format((Calendar) mockGregorianCalendar0);
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) null);
      Locale locale0 = Locale.CANADA;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(2, locale0);
      int int0 = 60;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(1762, "", 2, (-1), 0, 0, 259, 110, 824, (-896));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test621()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(3, "org.apache.commons.lang.time.FastDateFormat$TimeZoneDisplayKey");
      Locale locale0 = Locale.ITALIAN;
      String string0 = simpleTimeZone0.getDisplayName(locale0);
      Locale locale1 = Locale.ITALY;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 0, (TimeZone) simpleTimeZone0, locale1);
      Locale locale2 = Locale.TAIWAN;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale2);
      TimeZone timeZone0 = fastDateFormat1.getTimeZone();
      int[] intArray0 = new int[5];
      intArray0[0] = 0;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal daylight saving value: 0
      simpleTimeZone0.setDSTSavings(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test579()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.getPattern();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 3, locale0);
      String string1 = fastDateFormat1.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 60034
      FastDateFormat.getTimeInstance(60034, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test500()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-12), 1, 2);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      ChoiceFormat choiceFormat0 = new ChoiceFormat("");
      FastDateFormat fastDateFormat2 = (FastDateFormat)fastDateFormat0.clone();
      StringBuffer stringBuffer0 = new StringBuffer("");
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) null);
      Locale locale0 = Locale.lookup(linkedList0, list0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(1, (Locale) null);
      ZoneInfo zoneInfo0 = (ZoneInfo)fastDateFormat2.getTimeZone();
      int[] intArray0 = new int[0];
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      fastDateFormat0.parseToken("6>x%xK8qqH\"-V\"", intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test184()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (Locale) null);
      int int0 = (-416);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(3, "k_ch?m`KS2", 2, 3, 0, (-416), (-416), 3, 0, 1, 0, 1, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test134()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-12), 1, 2);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      ChoiceFormat choiceFormat0 = new ChoiceFormat("");
      Object object0 = fastDateFormat0.clone();
      StringBuffer stringBuffer0 = new StringBuffer("");
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 6);
      ParsePosition parsePosition0 = new ParsePosition(36);
      Object object1 = fastDateFormat0.parseObject("", parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Number
      choiceFormat0.format((Object) null, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test133()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.getPattern();
      TimeZone timeZone0 = TimeZone.getDefault();
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone((-2262), "yyyy'\u5E74'M'\u6708'd'\u65E5' EEEE ahh'\u65F6'mm'\u5206'ss'\u79D2' z", 117, 2, 0, 2, 117, 1, 122, 117, 703, 10, 1186);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (Locale) null);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(2, "k_ch?m`KS2");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -416
      FastDateFormat.getTimeInstance((-416), (TimeZone) simpleTimeZone0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1688()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-118), "EEEE, MMMM d, yyyy h:mm:ss a z");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1310
      FastDateFormat.getDateInstance((-1310), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1674()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.CHINA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -919
      FastDateFormat.getDateInstance((-919), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2346_dup1()  throws Throwable  {
    try {
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      String string0 = fastDateFormat0.getPattern();
      Locale locale1 = Locale.GERMAN;
      boolean boolean0 = locale1.hasExtensions();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 113
      FastDateFormat.getDateInstance(113, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1952()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, timeZone0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateInstance(95);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2286()  throws Throwable  {
    try {
      int int0 = 1;
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, timeZone0);
      int int1 = 95;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateInstance(95);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2347()  throws Throwable  {
    try {
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 118
      FastDateFormat.getDateInstance(118);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1961()  throws Throwable  {
    try {
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1);
      String string0 = fastDateFormat0.format((long) 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 118
      FastDateFormat.getDateInstance(118);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1015()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      Locale locale0 = Locale.FRANCE;
      Locale locale1 = Locale.JAPAN;
      String string0 = locale0.getDisplayName(locale1);
      String string1 = locale0.getDisplayName(locale1);
      FastDateFormat fastDateFormat0 = new FastDateFormat("", timeZone0, locale0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, timeZone0, locale0);
      ParsePosition parsePosition0 = new ParsePosition((-907));
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 3);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -45
      FastDateFormat.getDateInstance((-45));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test961()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("mG+v;(NyB#^/sE:F)");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test935()  throws Throwable  {
    try {
      Locale locale0 = Locale.JAPAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(1, locale0);
      Calendar calendar0 = MockCalendar.getInstance();
      String string0 = fastDateFormat0.format(calendar0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 901);
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "/nZhxaYRlcf_2l/@");
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1, locale0);
      String string1 = fastDateFormat2.toString();
      String string2 = fastDateFormat2.toString();
      Locale locale1 = locale0.stripExtensions();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: t
      FastDateFormat.getInstance("FastDateFormat[yyyy/MM/dd]", (TimeZone) null, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test843()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      String string0 = "";
      MockDate mockDate0 = null;
      mockDate0 = new MockDate("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test249()  throws Throwable  {
    try {
      Locale locale0 = Locale.JAPAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0);
      Calendar calendar0 = MockCalendar.getInstance();
      String string0 = fastDateFormat0.format(calendar0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(1, "/nZhxaYRlcf_2l/@", 93, 1, 1, 2, 0, 3, 3, (-1189), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      MockDate mockDate0 = null;
      mockDate0 = new MockDate("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup2()  throws Throwable  {
    try {
      int int0 = 0;
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, (TimeZone) null);
      int int1 = (-1);
      int int2 = 1;
      Locale locale0 = Locale.ROOT;
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("UF.cN2`'A", locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test282()  throws Throwable  {
    try {
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1392
      FastDateFormat.getDateInstance_original(1392);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72_dup1()  throws Throwable  {
    try {
      String string0 = "yng5B|^1Jv47rfnuL";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(786, "yng5B|^1Jv47rfnuL");
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (TimeZone) simpleTimeZone0);
      int int0 = 0;
      int int1 = (-3515);
      String string1 = null;
      SimpleTimeZone simpleTimeZone1 = null;
      simpleTimeZone1 = new SimpleTimeZone(0, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9780()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 1);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(3);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      boolean boolean0 = fastDateFormat1.getTimeZoneOverridesCalendar();
      Locale locale0 = Locale.FRENCH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2706
      FastDateFormat.getDateInstance_original(2706);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1593()  throws Throwable  {
    try {
      ZoneOffset zoneOffset0 = ZoneOffset.MIN;
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      Locale locale0 = Locale.GERMANY;
      Locale.setDefault(locale0);
      Locale locale1 = Locale.UK;
      String string0 = locale0.getDisplayName(locale1);
      String string1 = locale0.getDisplayScript();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, timeZone0, locale0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      FastDateFormat.getDateInstance(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}