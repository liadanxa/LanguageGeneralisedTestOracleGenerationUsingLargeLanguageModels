// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.Reader;
import java.io.Writer;
import java.lang.System;
import java.nio.Buffer;
import java.nio.CharBuffer;
import java.util.Collection;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
import java.util.ListIterator;
import java.util.function.Consumer;
import java.util.stream.IntStream;
import org.apache.commons.lang.text.StrBuilder;
import org.apache.commons.lang.text.StrMatcher;
import org.apache.commons.lang.text.StrTokenizer;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test5062()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder2 = strBuilder0.append((double) 1);
      StrBuilder strBuilder3 = strBuilder0.setLength(7);
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      Writer writer0 = strBuilder4.asWriter();
      String string0 = strBuilder1.leftString(1766);
      int int0 = strBuilder1.hashCode();
      StrBuilder strBuilder5 = strBuilder0.append((-373.5));
      StrBuilder strBuilder6 = strBuilder2.appendPadding(97, ')');
      int int1 = strBuilder1.indexOf("{8~|^yL<{<Ag`,g", 1766);
      char[] charArray0 = new char[7];
      charArray0[0] = ')';
      charArray0[1] = ')';
      charArray0[2] = ')';
      charArray0[3] = ')';
      charArray0[4] = ')';
      charArray0[5] = ')';
      charArray0[6] = ')';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 481
      strBuilder5.insert(481, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5200()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder2 = strBuilder0.append(0.0);
      StrBuilder strBuilder3 = strBuilder2.append((-1619L));
      Writer writer0 = strBuilder2.asWriter();
      StrBuilder strBuilder4 = strBuilder0.append((-1.0));
      Writer writer1 = strBuilder0.asWriter();
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder6 = strBuilder5.trim();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.replace(31, 31, "iE/)'sE1XUSC>2[x/d");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4648()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-!RdDM ~/pd}<");
      String string0 = strBuilder0.leftString(5);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}<");
      StrBuilder strBuilder2 = strBuilder1.append("-!RdD");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.deleteAll("-!RdDM ~/pd}<");
    }

public void test4357()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrMatcher strMatcher0 = StrMatcher.commaMatcher();
      StrBuilder strBuilder3 = strBuilder1.replace(strMatcher0, "0f(rmu/ei", 4, 4, 2067);
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2545()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2379()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = new StrBuilder("ws");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("ws");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2993()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4804()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(3374);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      CharBuffer charBuffer0 = CharBuffer.allocate(340);
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) charBuffer0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("");
      int int1 = strBuilder0.indexOf("java.class.version", 57);
      StrBuilder strBuilder1 = new StrBuilder(1185);
      StrBuilder strBuilder2 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 33
      strBuilder2.insert(33, (double) 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4593()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      String string0 = "*it5jM\\uhk!D ";
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) string0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("?s W");
      StrBuilder strBuilder2 = strBuilder0.deleteAll(string0);
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('l');
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 953
      strBuilder4.charAt(953);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3786()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      int int0 = strBuilder1.indexOf("&", 2);
      StrBuilder strBuilder2 = new StrBuilder(445);
      StrBuilder strBuilder3 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4
      strBuilder3.insert(4, (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3752()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('%');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      int int0 = strBuilder3.indexOf((String) null, (-1648));
      StrBuilder strBuilder4 = new StrBuilder(445);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1799()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder strBuilder1 = new StrBuilder("end < start");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("end < start");
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1149()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9");
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf("M+%S9");
      StrBuilder strBuilder2 = strBuilder1.deleteCharAt(0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test699()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", (String) null);
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test290()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('0');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[7];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      charArray0[3] = '0';
      char char0 = 'I';
      StringBuffer stringBuffer0 = new StringBuffer("end < start");
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) stringBuffer0);
      charArray0[4] = 'I';
      charArray0[5] = '0';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      String string0 = "os.name";
      int int0 = strBuilder1.indexOf("os.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test97()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Collection<StrBuilder> collection0 = null;
      String string0 = "}:`W\\aT\"A$O8";
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8");
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, (String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "");
      LinkedList<Object> linkedList0 = null;
      linkedList0 = new LinkedList<Object>((Collection<?>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2993()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4804()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(3374);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      CharBuffer charBuffer0 = CharBuffer.allocate(340);
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) charBuffer0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("");
      int int1 = strBuilder0.indexOf("java.class.version", 57);
      StrBuilder strBuilder1 = new StrBuilder(1185);
      StrBuilder strBuilder2 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 33
      strBuilder2.insert(33, (double) 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4593()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      String string0 = "*it5jM\\uhk!D ";
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) string0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("?s W");
      StrBuilder strBuilder2 = strBuilder0.deleteAll(string0);
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('l');
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 953
      strBuilder4.charAt(953);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3786()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      int int0 = strBuilder1.indexOf("&", 2);
      StrBuilder strBuilder2 = new StrBuilder(445);
      StrBuilder strBuilder3 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4
      strBuilder3.insert(4, (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3752()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('%');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      int int0 = strBuilder3.indexOf((String) null, (-1648));
      StrBuilder strBuilder4 = new StrBuilder(445);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1799()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder strBuilder1 = new StrBuilder("end < start");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("end < start");
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1149()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9");
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf("M+%S9");
      StrBuilder strBuilder2 = strBuilder1.deleteCharAt(0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test699()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", (String) null);
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test290()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('0');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[7];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      charArray0[3] = '0';
      char char0 = 'I';
      StringBuffer stringBuffer0 = new StringBuffer("end < start");
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) stringBuffer0);
      charArray0[4] = 'I';
      charArray0[5] = '0';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      String string0 = "os.name";
      int int0 = strBuilder1.indexOf("os.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test97()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Collection<StrBuilder> collection0 = null;
      String string0 = "}:`W\\aT\"A$O8";
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8");
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, (String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "");
      LinkedList<Object> linkedList0 = null;
      linkedList0 = new LinkedList<Object>((Collection<?>) null);
    }

public void test2993()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1475()  throws Throwable  {
    try {
      String string0 = "j4GLW5Pzdpld/+{x]:3";
      StrBuilder strBuilder0 = new StrBuilder("j4GLW5Pzdpld/+{x]:3");
      String string1 = "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter";
      StrBuilder strBuilder1 = strBuilder0.replaceAll("j4GLW5Pzdpld/+{x]:3", "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) strBuilder0;
      StrBuilder strBuilder2 = strBuilder1.setLength(1);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      int int0 = 1593;
      int int1 = (-1857);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder1.append("j4GLW5Pzdpld/+{x]:3", (-1857), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1462()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append(0.0);
      int int0 = strBuilder1.lastIndexOf("F5{rq2U)", 4217);
      StrBuilder strBuilder2 = strBuilder0.append((Object) strBuilder1);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder3 = strBuilder1.setLength(4217);
      StringBuffer stringBuffer0 = strBuilder3.toStringBuffer();
      StrBuilder strBuilder4 = strBuilder2.deleteAll("StrTokenizer[not tokenized yet]");
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) strBuilder4;
      objectArray0[1] = (Object) strBuilder1;
      StrBuilder strBuilder5 = strBuilder1.appendWithSeparators(objectArray0, "StrTokenizer[not tokenized yet]");
      String string1 = strBuilder2.substring(495);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder1.deleteAll(string1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1006()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      StrBuilder strBuilder4 = strBuilder2.replaceAll("$Il@rjgp<", "$Il@rjgp<");
      String string0 = strBuilder3.midString(1072, 1072);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test966()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("^aY~2q`d", "^aY~2q`d");
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) strBuilder0;
      StrBuilder strBuilder2 = strBuilder1.setLength(1);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      String string0 = strTokenizer0.previousToken();
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("^aY~2q`d");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1
      strBuilder2.setCharAt(1, 'R');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test448()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder0.append("", 1593, (-1857));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test96()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder1 = strBuilder0.insert(0, (float) 0);
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("PJ}43<fB+*o[-");
      StrBuilder strBuilder3 = strBuilder0.append(644.7);
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder strBuilder4 = strBuilder3.insert(0, 0.0F);
      String string0 = strBuilder4.substring(0, 0);
      StrBuilder strBuilder5 = strBuilder2.insert(0, (double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // length must be valid
      strBuilder2.append(strBuilder1, 0, (-741));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test50()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder1.append((double) 0);
      StrBuilder strBuilder3 = strBuilder1.append(0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1451
      strBuilder3.insert(1451, (Object) strBuilder2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test34()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      char[] charArray0 = new char[6];
      charArray0[0] = 'O';
      charArray0[1] = 'Q';
      charArray0[2] = 'r';
      charArray0[3] = 'T';
      charArray0[4] = '1';
      charArray0[5] = '7';
      StrBuilder strBuilder1 = strBuilder0.append(charArray0);
      StrBuilder strBuilder2 = strBuilder0.deleteAll((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 108
      strBuilder0.setCharAt(108, '7');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test32()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      String string0 = "user.language";
      StrBuilder strBuilder1 = strBuilder0.deleteAll("user.language");
      int int0 = 3;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3
      strBuilder1.insert(3, '^');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("]rng85W");
      int int0 = 114;
      char[] charArray0 = new char[5];
      charArray0[0] = '7';
      charArray0[1] = 'd';
      charArray0[2] = 'k';
      charArray0[3] = '-';
      char char0 = 'r';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 545
      strBuilder0.insert(545, (long) 114);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1462()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append(0.0);
      int int0 = strBuilder1.lastIndexOf("F5{rq2U)", 4217);
      StrBuilder strBuilder2 = strBuilder0.append((Object) strBuilder1);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder3 = strBuilder1.setLength(4217);
      StringBuffer stringBuffer0 = strBuilder3.toStringBuffer();
      StrBuilder strBuilder4 = strBuilder2.deleteAll("StrTokenizer[not tokenized yet]");
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) strBuilder4;
      objectArray0[1] = (Object) strBuilder1;
      StrBuilder strBuilder5 = strBuilder1.appendWithSeparators(objectArray0, "StrTokenizer[not tokenized yet]");
      String string1 = strBuilder2.substring(495);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder1.deleteAll(string1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1006()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      StrBuilder strBuilder4 = strBuilder2.replaceAll("$Il@rjgp<", "$Il@rjgp<");
      String string0 = strBuilder3.midString(1072, 1072);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    }

public void test5212()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadLeft(29, 29, 'h');
      StrBuilder strBuilder2 = strBuilder1.clear();
      StrBuilder strBuilder3 = strBuilder2.append("_MM|L,O_", 0, 0);
      StrBuilder strBuilder4 = strBuilder1.append(2);
      StrBuilder strBuilder5 = new StrBuilder('2');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.deleteAll("4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3141()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadLeft(29, 29, 'h');
      StrBuilder strBuilder2 = strBuilder0.deleteAll('2');
      StrBuilder strBuilder3 = strBuilder1.clear();
      StrBuilder strBuilder4 = strBuilder3.append("_MM|L,O_", 0, 0);
      StrBuilder strBuilder5 = strBuilder1.append(2);
      StrBuilder strBuilder6 = new StrBuilder(", Length: 0");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.deleteAll("4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8449()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.io.tmpdir", "[Defects4J_BugReport_Violation]");
      char[] charArray0 = new char[13];
      charArray0[0] = 'q';
      charArray0[2] = 'U';
      StrBuilder strBuilder2 = strBuilder0.append(charArray0);
      strBuilder2.buffer = charArray0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.deleteAll('U');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9095()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = strBuilder0.lastIndexOf(strMatcher0);
      strBuilder_StrBuilderReader0.reset();
      strBuilder0.size = 361;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10561()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("t&{");
      StrBuilder strBuilder2 = strBuilder1.append(1.0F);
      String string0 = strBuilder1.midString((-1783), 43);
      strBuilder0.size = 361;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8026()  throws Throwable  {
    try {
      int int0 = 91;
      StrBuilder strBuilder0 = new StrBuilder(91);
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("WGEo-Cu/2%qE.6(cHJ}");
      StrBuilder strBuilder2 = strBuilder1.append(1903L);
      StrBuilder strBuilder3 = strBuilder0.deleteAll('3');
      StrBuilder strBuilder4 = strBuilder3.ensureCapacity(91);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 91
      strBuilder3.insert(91, (double) 91);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder0.size = 361;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6677()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("Ey");
      StrBuilder strBuilder2 = strBuilder1.setNewLineText("awt.toolkit");
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("Ey");
      StrMatcher strMatcher0 = StrMatcher.charMatcher('k');
      StrMatcher strMatcher1 = StrMatcher.charMatcher('k');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("Ey");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3558()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      char char0 = '*';
      StrBuilder strBuilder1 = strBuilder0.append(14L);
      StrBuilder strBuilder2 = strBuilder1.ensureCapacity((-2627));
      String string0 = "*gmqa~`";
      StrBuilder strBuilder3 = strBuilder2.append("*gmqa~`");
      int int0 = 1000;
      strBuilder0.size = 1000;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.deleteAll('*');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9925()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      int int0 = strBuilder0.indexOf("");
      StrBuilder strBuilder2 = strBuilder0.ensureCapacity(108);
      StrBuilder strBuilder3 = strBuilder1.append(false);
      StrBuilder strBuilder4 = strBuilder2.append("'\"");
      StrMatcher.TrimMatcher strMatcher_TrimMatcher0 = new StrMatcher.TrimMatcher();
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("'\"");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.deleteAll("'\"");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10172()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("end < start");
      StrMatcher strMatcher0 = StrMatcher.trimMatcher();
      int int0 = strBuilder0.lastIndexOf(strMatcher0);
      StrMatcher strMatcher1 = StrMatcher.stringMatcher((String) null);
      StrBuilder strBuilder1 = strBuilder0.replaceFirst(strMatcher0, "end < start");
      strBuilder0.size = 845;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("end < start");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10971()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("end < start");
      StringBuffer stringBuffer0 = new StringBuffer("end < start");
      Writer writer0 = strBuilder0.asWriter();
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      strBuilder0.size = 845;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("end < start");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10736()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("end < start");
      strBuilder0.size = 845;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("end < start");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7956()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      strBuilder0.size = 361;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1209()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("defects4j.instrumentation.enabled");
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder0.size = 361;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.deleteAll("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1985()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(,*=2gafNLYfb#N");
      StrMatcher.TrimMatcher strMatcher_TrimMatcher0 = new StrMatcher.TrimMatcher();
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("(,*=2gafNLYfb#N", "(,*=2gafNLYfb#N");
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("4I");
      strBuilder1.size = 3188;
      StrBuilder strBuilder2 = strBuilder1.setLength(3188);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.deleteAll("(,*=2gafNLYfb#N");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2326()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-90));
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      linkedList0.addLast(strBuilder0);
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Collection) linkedList0, "mO12,e]+l:a(-xh?");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("1.3", "u.p.H");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer1.reset();
      StrBuilder strBuilder3 = strBuilder1.replaceAll("3RAaL9qL4S", "1.3");
      char[] charArray0 = new char[4];
      charArray0[0] = ';';
      charArray0[1] = ';';
      charArray0[2] = '{';
      charArray0[3] = 'S';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 576
      strBuilder0.insert(576, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2080()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      String string0 = "";
      StrBuilder strBuilder2 = strBuilder0.append("");
      int int0 = 747;
      StrBuilder strBuilder3 = new StrBuilder(410);
      StrBuilder strBuilder4 = new StrBuilder("");
      int int1 = 512;
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder6.trim();
      StrBuilder strBuilder8 = new StrBuilder("@,4~");
      int int2 = 110;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.toCharArray(747, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1838()  throws Throwable  {
    try {
      String string0 = "[Defects4J_BugReport_Violation]";
      StrBuilder strBuilder0 = new StrBuilder("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder2 = strBuilder0.append("");
      int int0 = 747;
      StrBuilder strBuilder3 = new StrBuilder(410);
      StrBuilder strBuilder4 = new StrBuilder("");
      int int1 = 512;
      char[] charArray0 = null;
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder6.trim();
      StrBuilder strBuilder8 = new StrBuilder("@,4~");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.toCharArray(747, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1064()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      strBuilder0.size = (-1735);
      StrBuilder strBuilder1 = strBuilder0.replaceFirst("`/Ci8]>/)D1a\"bw331", "`/Ci8]>/)D1a\"bw331");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      boolean boolean0 = strBuilder1.contains(strMatcher0);
      boolean boolean1 = strBuilder0.contains((String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = '9';
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      boolean boolean2 = strBuilder_StrBuilderReader0.markSupported();
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder2.replaceAll("0", "");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.append(charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1265()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      Writer writer0 = strBuilder0.asWriter();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder2 = strBuilder1.deleteAll("user.name");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset();
      String string0 = strBuilder0.midString(114, 5);
      StrBuilder strBuilder3 = strBuilder1.append(strBuilder0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll('8');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder4.indexOf("\"uD[cIM`:*u", 2);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 114
      strBuilder0.insert(114, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1960()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-90));
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      linkedList0.addLast(strBuilder0);
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Collection) linkedList0, "mO12,e]+l:a(-xh?");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("1.3", "u.p.H");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer1.reset();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher((char[]) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -90
      strBuilder1.insert((-90), (float) (-90));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test356()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("[Q");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst(',');
      int int0 = strBuilder1.indexOf("[Q", 0);
      StrBuilder strBuilder2 = strBuilder1.insert(0, "[Q");
      StrMatcher strMatcher0 = StrMatcher.charMatcher(',');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 44
      strBuilder2.insert(44, (char[]) null, 3216, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1217()  throws Throwable  {
    try {
      String string0 = "[Defects4J_BugReport_Violation]";
      StrBuilder strBuilder0 = new StrBuilder("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder2 = strBuilder0.append("");
      StrBuilder strBuilder3 = new StrBuilder(410);
      StrBuilder strBuilder4 = new StrBuilder("");
      int int0 = 512;
      char[] charArray0 = null;
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder6.trim();
      StrBuilder strBuilder8 = new StrBuilder("@,4~");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.toCharArray(747, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2145()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      Writer writer0 = strBuilder0.asWriter();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("", "");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder0.midString(114, 5);
      StrBuilder strBuilder2 = strBuilder1.append(strBuilder0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll('8');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder3.indexOf("\"uD[cIM`:*u", 2);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 114
      strBuilder0.insert(114, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2543()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = new StrBuilder("/[b-2");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("/[b-2");
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance("/[b-2");
      StrBuilder strBuilder3 = strBuilder1.appendWithSeparators((Iterator) strTokenizer0, "");
      StrBuilder strBuilder4 = strBuilder0.minimizeCapacity();
      char char0 = 'N';
      StringBuffer stringBuffer0 = null;
      stringBuffer0 = new StringBuffer((-628));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1995()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-2985));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.close();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write((-869));
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc");
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((Object) "a2#U YF'@2Xhc", (-2985), 'O');
      char[] charArray0 = new char[4];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      StrBuilder strBuilder4 = strBuilder0.append(charArray0, 0, 0);
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = strBuilder2.trim();
      String string0 = "ZaOo_#a+|9~Pb";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append("ZaOo_#a+|9~Pb", (-2349), 97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2365()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("[Q");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst(',');
      int int0 = strBuilder1.indexOf("[Q", 0);
      StrBuilder strBuilder2 = strBuilder1.insert(0, "[Q");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 44
      strBuilder2.insert(44, (char[]) null, 3216, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2437()  throws Throwable  {
    try {
      String string0 = "[Q";
      StrBuilder strBuilder0 = new StrBuilder("[Q");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst(',');
      int int0 = strBuilder1.indexOf("[Q", 0);
      StrBuilder strBuilder2 = strBuilder1.insert(0, "[Q");
      StrMatcher strMatcher0 = StrMatcher.charMatcher(',');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 44
      strBuilder2.insert(44, (char[]) null, 3216, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2590()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("length must be valid");
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      linkedList0.addLast(strBuilder0);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("1.3", "");
      StrBuilder strBuilder2 = strBuilder1.deleteFirst("@;b(KoOL2@)HEyd'M^K");
      char char0 = 'P';
      int int0 = (-653);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -653
      strBuilder2.insert((-653), 'P');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1974()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("length must be valid");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("length must be valid", (String) null);
      StrBuilder strBuilder2 = strBuilder0.deleteAll((String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset();
      StrBuilder strBuilder3 = strBuilder1.append((String) null);
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadLeft(3, 3, 'U');
      String string0 = strBuilder0.getNullText();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      char[] charArray0 = new char[5];
      charArray0[0] = 'U';
      charArray0[1] = '*';
      charArray0[2] = 'h';
      charArray0[3] = 'g';
      charArray0[4] = 'q';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderReader0.read(charArray0, 3, (-1220));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1777()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('v');
      int int0 = strBuilder0.indexOf("", 31);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 100
      strBuilder1.insert(100, "!w;#<Msf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1473()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      linkedList0.addLast(strBuilder0);
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Collection) linkedList0, "B");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("SAA?bPnZPZI~I?g:", "1.3");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset();
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder0.insert(117, (float) 117);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1154()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-2985));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.close();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('\'');
      String string0 = "Qf7t4mmfA-gqbx!,";
      int int0 = strBuilder1.indexOf("Qf7t4mmfA-gqbx!,", (-1464));
      StrBuilder strBuilder2 = new StrBuilder(117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2985
      strBuilder2.insert((-2985), "Qf7t4mmfA-gqbx!,");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test797()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      Writer writer0 = strBuilder0.asWriter();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("lFk_bc^A2G.dH%y?", "|,/|Ih/*USp%fbA2<");
      StrBuilder strBuilder2 = strBuilder0.deleteAll("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset();
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4701
      strBuilder0.insert((-4701), (float) (-4701));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test773()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(1467);
      char char0 = 'A';
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(1467, 1467, 'A');
      String string0 = ">OO(C1?ksu";
      StrBuilder strBuilder2 = strBuilder1.deleteAll(">OO(C1?ksu");
      StrBuilder strBuilder3 = strBuilder0.append((long) 1467);
      StrBuilder strBuilder4 = strBuilder0.minimizeCapacity();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1734
      strBuilder4.insert((-1734), (double) (-1734));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test771()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-2985));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.close();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write((-869));
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc");
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((Object) "a2#U YF'@2Xhc", (-2985), 'O');
      char[] charArray0 = new char[4];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      charArray0[3] = 'O';
      StrBuilder strBuilder4 = strBuilder0.append(charArray0, 0, 0);
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = strBuilder2.trim();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // length must be valid
      strBuilder5.append("ZaOo_#a+|9~Pb", 5, 97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test522()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-2985));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.close();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc");
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((Object) "a2#U YF'@2Xhc", (-2985), 'O');
      char[] charArray0 = new char[4];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      charArray0[3] = 'O';
      StrBuilder strBuilder4 = strBuilder0.append(charArray0, 0, 0);
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("a2#U YF'@2Xhc");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = strBuilder2.trim();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // length must be valid
      strBuilder5.append("ZaOo_#a+|9~Pb", 5, 97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test228()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("hb*~");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst(',');
      int int0 = strBuilder1.indexOf("hb*~", 0);
      StrBuilder strBuilder2 = strBuilder1.insert(0, "hb*~");
      StrMatcher strMatcher0 = StrMatcher.charMatcher(',');
      StrBuilder strBuilder3 = strBuilder2.replace(strMatcher0, ";^%%l>y8~NF|;", 0, 0, (-392));
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      char[] charArray0 = new char[5];
      charArray0[0] = ',';
      charArray0[1] = 'b';
      StrBuilder strBuilder4 = strBuilder1.deleteAll('b');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      charArray0[2] = ',';
      charArray0[3] = ',';
      charArray0[4] = ',';
      int int1 = strBuilder_StrBuilderReader0.read(charArray0, 0, 0);
      boolean boolean0 = strBuilder_StrBuilderReader0.markSupported();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2385
      strBuilder0.insert(2385, 66);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test54()  throws Throwable  {
    try {
      String string0 = "length must be valid";
      StrBuilder strBuilder0 = new StrBuilder("length must be valid");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("length must be valid");
      int int0 = 0;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 0
      strBuilder0.setCharAt(0, '4');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test48()  throws Throwable  {
    try {
      int int0 = 1915;
      StrBuilder strBuilder0 = new StrBuilder(1915);
      StrBuilder strBuilder1 = strBuilder0.deleteAll("t~\"");
      char char0 = '.';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1915
      strBuilder0.setCharAt(1915, '.');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test42()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      strBuilder0.size = (-1735);
      StrBuilder strBuilder1 = strBuilder0.replaceFirst("`/Ci8]>/)D1a\"bw331", "`/Ci8]>/)D1a\"bw331");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      boolean boolean0 = strBuilder1.contains(strMatcher0);
      boolean boolean1 = strBuilder0.contains((String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = '9';
      charArray0[1] = '-';
      charArray0[2] = '>';
      charArray0[3] = 'c';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1735
      strBuilder1.insert((-1735), charArray0, 0, (-2175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test30()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-2985));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.close();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder2 = strBuilder0.append("a2#U YF'@2Xhc");
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((Object) "a2#U YF'@2Xhc", (-2985), 'O');
      char[] charArray0 = new char[4];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      charArray0[3] = 'O';
      StrBuilder strBuilder4 = strBuilder0.append(charArray0, 0, 0);
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("[Defects4J_BugReport_Violation]");
      boolean boolean0 = strBuilder0.isEmpty();
      StrBuilder strBuilder6 = strBuilder2.trim();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // length must be valid
      strBuilder5.append("ZaOo_#a+|9~Pb", 0, 97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2513()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      linkedList0.addLast(strBuilder0);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("SAA?bPnZPZI~I?g:", "1.3");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("1.3");
      char char0 = 'P';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder0.insert(117, 'P');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test26()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Z");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst(',');
      int int0 = strBuilder1.indexOf("Z", 0);
      StrBuilder strBuilder2 = strBuilder1.insert(0, "Z");
      StrMatcher strMatcher0 = StrMatcher.charMatcher(',');
      StrBuilder strBuilder3 = strBuilder2.replace(strMatcher0, ";^%%l>y8~NF|;", 0, 0, (-392));
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      char[] charArray0 = new char[5];
      charArray0[0] = ',';
      charArray0[1] = 'b';
      StrBuilder strBuilder4 = strBuilder1.deleteAll('b');
      StrTokenizer strTokenizer1 = strBuilder1.asTokenizer();
      charArray0[2] = ',';
      charArray0[3] = ',';
      charArray0[4] = ',';
      int int1 = strBuilder_StrBuilderReader0.read(charArray0, 0, 0);
      boolean boolean0 = strBuilder_StrBuilderReader0.markSupported();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2385
      strBuilder0.insert(2385, 66);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      String string0 = "";
      StrBuilder strBuilder0 = new StrBuilder("");
      StringBuffer stringBuffer0 = new StringBuffer();
      int int0 = 0;
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("Q(sR0");
      int int1 = strBuilder0.indexOf(strMatcher0, 1076);
      StringBuffer stringBuffer1 = stringBuffer0.insert(0, '6');
      int int2 = (-306);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -306
      stringBuffer1.insert((-306), (char[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      int int0 = 1484;
      StrBuilder strBuilder0 = new StrBuilder(1484);
      String string0 = "[Defects4J_BugReport_Violation]";
      StrBuilder strBuilder1 = strBuilder0.append("[Defects4J_BugReport_Violation]");
      int int1 = 1459;
      char char0 = '7';
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadLeft(1484, 1459, '7');
      int int2 = (-166);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -166
      strBuilder2.insert((-166), (-166));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test797()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      Writer writer0 = strBuilder0.asWriter();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("lFk_bc^A2G.dH%y?", "|,/|Ih/*USp%fbA2<");
      StrBuilder strBuilder2 = strBuilder0.deleteAll("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.reset();
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4701
      strBuilder0.insert((-4701), (float) (-4701));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}