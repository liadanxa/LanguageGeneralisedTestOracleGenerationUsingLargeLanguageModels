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

public class PassingTests {

public void test5307()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-!RdDM ~/pd}<");
      String string0 = strBuilder0.leftString(5);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}

public void test4705()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder2 = strBuilder0.append(0.0);
      Writer writer0 = strBuilder2.asWriter();
      StrBuilder strBuilder3 = strBuilder1.append((-11));
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadLeft((Object) strBuilder0, (-11), '%');
      boolean boolean0 = strBuilder1.isEmpty();
      StrBuilder strBuilder5 = strBuilder2.replaceFirst('=', 'p');
      StrBuilder strBuilder6 = strBuilder1.deleteAll_original("MYg_E;QSE");
      LinkedList<StrBuilder> linkedList0 = new LinkedList<StrBuilder>();
      StrBuilder strBuilder7 = strBuilder6.appendWithSeparators((Collection) linkedList0, "iE/)'sE1XUSC>2[x/d");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write((-1251));
      StrMatcher strMatcher0 = StrMatcher.commaMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder6.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setIgnoredMatcher(strMatcher0);
      StrBuilder strBuilder8 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, "iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder9 = strBuilder0.replaceAll(strMatcher0, "");
      StrBuilder strBuilder10 = new StrBuilder("");
      StrBuilder strBuilder11 = strBuilder10.replaceAll("o", "l8 <5w2M~V*OiR#dG");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1530
      strBuilder7.substring((-1530));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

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

public void test4648()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-!RdDM ~/pd}<");
      String string0 = strBuilder0.leftString(5);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}

public void test3526()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-!RdDM ~/pd}<");
      String string0 = strBuilder0.leftString(5);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}

public void test3107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-!RdDM ~/pd}<");
      String string0 = strBuilder0.leftString(5);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}

public void test391()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrMatcher strMatcher0 = StrMatcher.commaMatcher();
      char[] charArray0 = new char[7];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      charArray0[3] = '0';
      charArray0[4] = '0';
      charArray0[5] = '0';
      charArray0[6] = '0';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('0');
      StrBuilder strBuilder2 = new StrBuilder('0');
      StrBuilder strBuilder3 = strBuilder1.appendNewLine();
      int int0 = strBuilder1.lastIndexOf(strMatcher0, 0);
      int int1 = strBuilder1.indexOf(strMatcher0, (-1));
      StrBuilder strBuilder4 = new StrBuilder("eE$5zh>qo;B_W,uP#");
      StrBuilder strBuilder5 = strBuilder3.appendFixedWidthPadLeft((Object) strBuilder4, 117, 's');
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance();
      StrBuilder strBuilder6 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, (String) null);
      StrBuilder strBuilder7 = strBuilder4.deleteFirst("0lFxFNz)");
      StrBuilder strBuilder8 = strBuilder1.appendWithSeparators((Iterator) strTokenizer0, "v/G(ex(Yt");
      StrBuilder strBuilder9 = strBuilder3.replaceAll(strMatcher1, (String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder7.replace(strMatcher1, (String) null, (-1), 1792, 3336);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9828()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder((-4910));
      StrBuilder strBuilder2 = strBuilder1.appendNewLine();
      StrBuilder strBuilder3 = strBuilder2.replaceAll("length must be valid", "");
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadRight(10, 10, 'C');
      StrBuilder strBuilder5 = strBuilder2.ensureCapacity((-4532));
      String string0 = strBuilder0.leftString((-3519));
      StrBuilder strBuilder6 = strBuilder5.append(1);
      int int0 = strBuilder5.indexOf("", (-4532));
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder7.deleteAll("@&[8sD#oC`V");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 39
      strBuilder0.insert(39, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9249()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder((-4910));
      StrBuilder strBuilder2 = strBuilder1.appendNewLine();
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("");
      StrBuilder strBuilder4 = strBuilder2.replaceAll("length must be valid", "");
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(10, 10, 'C');
      StrBuilder strBuilder6 = strBuilder2.ensureCapacity((-4532));
      int int0 = strBuilder6.indexOf("", (-4532));
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder7.deleteFirst((StrMatcher) null);
      int int1 = strBuilder2.indexOf("Invalid offset: ", 246);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder8.replace((StrMatcher) null, "", 30, 0, 30);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('%', '7');
      StrBuilder strBuilder3 = strBuilder2.append(strBuilder0);
      StrBuilder strBuilder4 = strBuilder0.clear();
      StrBuilder strBuilder5 = strBuilder4.appendNewLine();
      StrBuilder strBuilder6 = strBuilder4.replaceAll(".\"lD^:rj{BnK.", "|*[qIlO'");
      strBuilder6.size = 0;
      int int0 = 102;
      StrBuilder strBuilder7 = strBuilder0.ensureCapacity(102);
      StrBuilder strBuilder8 = strBuilder7.append(1602.444666);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int1 = strBuilder8.lastIndexOf((StrMatcher) strMatcher_NoMatcher0, 0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      String string0 = "length must be valid";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -58
      strBuilder_StrBuilderWriter0.append((CharSequence) "length must be valid", 57, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      String string0 = null;
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original((String) null);
      int int0 = (-1749);
      char[] charArray0 = new char[6];
      charArray0[0] = '8';
      char char0 = 'T';
      charArray0[1] = 'T';
      charArray0[2] = 'a';
      char char1 = '1';
      charArray0[3] = '1';
      charArray0[4] = '/';
      char char2 = 'c';
      charArray0[5] = 'c';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1749
      strBuilder1.getChars((-1749), 116, charArray0, (-1749));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Irix");
      String string0 = strBuilder0.toString();
      StrMatcher strMatcher0 = StrMatcher.tabMatcher();
      int int0 = strBuilder0.indexOf(strMatcher0, 1187);
      StrBuilder strBuilder1 = strBuilder0.trim();
      StrBuilder strBuilder2 = strBuilder1.replaceFirst(strMatcher0, "Irix");
      int int1 = 0;
      strBuilder1.validateIndex(0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll("Irix");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.substring(1324);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test6010()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(1866);
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadLeft(2766, (-4233), 'j');
      StrBuilder strBuilder6 = new StrBuilder((-4233));
      boolean boolean0 = strBuilder6.contains('k');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder5.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write("");
      int int0 = strBuilder6.indexOf("", 2766);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append(">w4i`#Y", (-265), (-265));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6476()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(1866);
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadLeft(2766, (-4233), 'j');
      StrBuilder strBuilder6 = new StrBuilder((-4233));
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder5.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write("");
      int int0 = strBuilder6.indexOf("", 2766);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append(">w4i`#Y", (-265), (-265));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6596()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("#H Y>@Ok;j8GQQ9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("2X`#}o5JuoOFr_np9", "./f:bt|D:");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder2 = new StrBuilder(301);
      StrBuilder strBuilder3 = strBuilder0.deleteAll("#H Y>@Ok;j8GQQ9");
      StrBuilder strBuilder4 = new StrBuilder(2);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2508
      strBuilder4.deleteCharAt((-2508));
    }

public void test6569()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("#H Y>@Ok;j8GQQ9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("2X`#}o5JuoOFr_np9", "./f:bt|D:");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder2 = new StrBuilder(301);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder2.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.setCharAt(3, 'a');
      strBuilder_StrBuilderReader0.reset();
      strBuilder_StrBuilderReader0.reset();
      StrBuilder strBuilder4 = strBuilder1.replaceFirst("#H Y>@Ok;j8GQQ9", "Invalid offset: ");
      strBuilder_StrBuilderReader0.reset();
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.append(strBuilder1);
      String string0 = strBuilder0.rightString(1421);
      char[] charArray0 = strBuilder1.toCharArray();
      int int0 = strBuilder0.indexOf("");
      StrBuilder strBuilder7 = new StrBuilder();
      int int1 = strBuilder1.indexOf("j0U)b=l>du$z@@", 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder7.toCharArray((-1), 0);
    }

public void test2330()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`FYUqIi3cPu2");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("1'OQ-ErL6qQq;9");
      StrBuilder strBuilder2 = strBuilder1.deleteAll("2g<o b<*^_Y");
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "2g<o b<*^_Y");
      StrBuilder strBuilder3 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder4 = new StrBuilder(47);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder2.replaceAll("`FYUqIi3cPu2", "`FYUqIi3cPu2");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.replace(403, 2, "2g<o b<*^_Y");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2183()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("LB;Jj;tV6");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("", "./f:bt|D:");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst("java.specification.version", (String) null);
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher1 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher();
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("{");
      char[] charArray0 = new char[5];
      charArray0[0] = 'W';
      charArray0[1] = '?';
      charArray0[2] = 'i';
      charArray0[3] = '-';
      charArray0[4] = '[';
      StrMatcher strMatcher2 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = strBuilder0.deleteAll(strMatcher2);
      StrBuilder strBuilder6 = strBuilder3.clear();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -925
      strBuilder4.toCharArray((-925), (-2546));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1099()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`FYUqIi3cPu2");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("1'OQ-ErL6qQq;9");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("`FYUqIi3cPu2");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      strBuilder_StrBuilderWriter1.write(")``*4.78");
      strBuilder_StrBuilderWriter1.write((String) null);
      int int0 = strBuilder0.indexOf('I');
      StrBuilder strBuilder3 = strBuilder1.append(1.0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher();
      StrBuilder strBuilder4 = strBuilder3.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      char[] charArray0 = new char[2];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = strBuilder3.deleteAll(strMatcher1);
      StrBuilder strBuilder6 = strBuilder1.clear();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2546
      strBuilder0.toCharArray((-2546), (-925));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test905()  throws Throwable  {
    try {
      String string0 = "os.arch";
      StrBuilder strBuilder0 = new StrBuilder("os.arch");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("B#F@X%f");
      StrBuilder strBuilder2 = strBuilder0.append((StringBuffer) null);
      char[] charArray0 = new char[9];
      charArray0[0] = 'S';
      charArray0[1] = 'F';
      charArray0[2] = 'C';
      charArray0[3] = '';
      charArray0[6] = '>';
      charArray0[5] = '0';
      charArray0[6] = '&';
      charArray0[7] = 'X';
      charArray0[8] = 'U';
      StrBuilder strBuilder3 = strBuilder1.append(charArray0);
      int int0 = strBuilder0.lastIndexOf("os.arch", (-320));
      StrMatcher strMatcher0 = StrMatcher.trimMatcher();
      char[] charArray1 = new char[0];
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      strMatcher0.isMatch(charArray1, (-1), (-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test100()  throws Throwable  {
    try {
      String string0 = "os.arch";
      StrBuilder strBuilder0 = new StrBuilder("os.arch");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder2 = strBuilder0.append((StringBuffer) null);
      char[] charArray0 = new char[9];
      charArray0[0] = 'S';
      charArray0[1] = 'F';
      charArray0[2] = 'C';
      charArray0[3] = '';
      charArray0[4] = '>';
      charArray0[5] = '0';
      charArray0[6] = '&';
      charArray0[7] = 'X';
      charArray0[8] = 'U';
      StrBuilder strBuilder3 = strBuilder1.append(charArray0);
      int int0 = strBuilder0.lastIndexOf("os.arch", (-320));
      StrMatcher strMatcher0 = StrMatcher.trimMatcher();
      char[] charArray1 = new char[0];
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      strMatcher0.isMatch(charArray1, (-1), (-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test78()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(305);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder2 = strBuilder0.deleteAll("");
      String string0 = strBuilder0.getNewLineText();
      StrBuilder strBuilder3 = strBuilder2.deleteAll('4');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string1 = "";
      StrBuilder strBuilder4 = strBuilder2.replaceAll("_}AY)]FJfL}5", "");
      StrBuilder strBuilder5 = strBuilder2.appendWithSeparators((Iterator) strBuilder_StrBuilderTokenizer0, (String) null);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("", 305, (-812));
    }

public void test78()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(305);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder2 = strBuilder0.deleteAll("");
      String string0 = strBuilder0.getNewLineText();
      StrBuilder strBuilder3 = strBuilder2.deleteAll('4');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string1 = "";
      StrBuilder strBuilder4 = strBuilder2.replaceAll("_}AY)]FJfL}

public void test6528()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder1 = strBuilder0.trim();
      StrBuilder strBuilder2 = strBuilder0.appendNewLine();
      StrBuilder strBuilder3 = strBuilder2.append(strBuilder0);
      StrBuilder strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StringBuffer stringBuffer0 = new StringBuffer("length must be valid");
      StringBuffer stringBuffer1 = new StringBuffer("");
      StrBuilder strBuilder5 = strBuilder0.deleteAll((String) null);
      boolean boolean0 = strBuilder4.startsWith("<Zn&w~T@h^0wOZ+&R(=");
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder6 = new StrBuilder("");
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder7.deleteFirst("b");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder2.new StrBuilderReader();
      boolean boolean1 = strBuilder_StrBuilderReader0.ready();
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('6');
      StrBuilder strBuilder9 = strBuilder0.replaceFirst((StrMatcher) strMatcher_CharMatcher0, "b");
      StrBuilder strBuilder10 = strBuilder7.replaceAll('6', '6');
      char[] charArray0 = new char[4];
      charArray0[0] = '6';
      charArray0[1] = '6';
      charArray0[2] = '6';
      charArray0[3] = '6';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderReader0.read(charArray0, 101, 101);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11234()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.language");
      StrBuilder strBuilder1 = strBuilder0.append(5);
      StrBuilder strBuilder2 = strBuilder1.replaceAll("user.language", ":N ;.|E/#v2");
      StrBuilder strBuilder3 = strBuilder2.deleteAll("");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = new StrBuilder("FKl,Wd$e;,di");
      StrBuilder strBuilder6 = new StrBuilder(5);
      StrBuilder strBuilder7 = strBuilder2.append('\"');
      boolean boolean0 = strBuilder7.contains("");
      StrBuilder strBuilder8 = new StrBuilder((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1804
      strBuilder1.insert((-1804), ",?&NNOiMnUZkc1jw");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8961()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.language");
      StrBuilder strBuilder1 = strBuilder0.ensureCapacity(2401);
      StrBuilder strBuilder2 = strBuilder0.append(2401);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      StrBuilder strBuilder3 = strBuilder1.setNullText("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder2.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer1.cloneReset();
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 2401, '(');
      StrBuilder strBuilder6 = strBuilder1.replaceAll("user.language", "[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder7 = strBuilder0.replaceAll((String) null, ":T,$");
      StrBuilder strBuilder8 = strBuilder2.replaceFirst("XsJX7w RkLDM=K", (String) null);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      strBuilder_StrBuilderReader0.mark(1721);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder7.append(stringBuffer0, 1721, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test158()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendPadding(115, 'Y');
      String string0 = strBuilder1.rightString(1689);
      StrBuilder strBuilder2 = strBuilder0.appendPadding(115, 'Y');
      Reader reader0 = strBuilder2.asReader();
      StrBuilder strBuilder3 = strBuilder0.setLength(115);
      StrBuilder strBuilder4 = strBuilder0.replaceAll("6!-YZ`", "m5xZi#(gQhoh)");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2530
      strBuilder2.insert(2530, "6!-YZ`");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9041()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll((StrMatcher) strMatcher_NoMatcher0, "user.home");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder2.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("P");
      boolean boolean0 = strBuilder2.contains((StrMatcher) strMatcher_NoMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder7 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder7.toCharArray();
      StrBuilder strBuilder8 = strBuilder0.append('V');
      StrBuilder strBuilder9 = strBuilder4.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      StrBuilder strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ");
      String string0 = strBuilder2.getNullText();
      int int0 = strBuilder11.hashCode();
      StrBuilder strBuilder12 = new StrBuilder(0);
      StrBuilder strBuilder13 = strBuilder7.insert(0, 867.368F);
      boolean boolean1 = strBuilder11.contains("");
      int int1 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8118()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      char char0 = 'V';
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder2.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("P");
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder7 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder7.toCharArray();
      StrBuilder strBuilder8 = strBuilder0.append('V');
      StrBuilder strBuilder9 = strBuilder4.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      StrBuilder strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ");
      String string0 = strBuilder2.getNullText();
      int int0 = strBuilder11.hashCode();
      StrBuilder strBuilder12 = new StrBuilder(0);
      StrBuilder strBuilder13 = strBuilder7.insert(0, 867.368F);
      boolean boolean1 = strBuilder11.contains("");
      int int1 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6569_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder2.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("P");
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder7 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder7.toCharArray();
      StrBuilder strBuilder8 = strBuilder0.append('V');
      StrBuilder strBuilder9 = strBuilder4.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      StrBuilder strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ");
      String string0 = strBuilder2.getNullText();
      int int0 = strBuilder11.hashCode();
      StrBuilder strBuilder12 = new StrBuilder(0);
      StrBuilder strBuilder13 = strBuilder7.insert(0, 867.368F);
      boolean boolean1 = strBuilder11.contains("");
      int int1 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8816()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder3 = strBuilder1.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder4 = strBuilder1.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("P");
      boolean boolean0 = strBuilder1.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder6 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.append('V');
      StrBuilder strBuilder8 = strBuilder3.appendNewLine();
      StrBuilder strBuilder9 = strBuilder8.reverse();
      StrBuilder strBuilder10 = strBuilder6.deleteFirst("Invalid offset: ");
      String string0 = strBuilder0.getNullText();
      int int0 = strBuilder10.hashCode();
      StrBuilder strBuilder11 = new StrBuilder(0);
      StrBuilder strBuilder12 = strBuilder6.insert(0, 867.368F);
      boolean boolean1 = strBuilder10.contains("");
      int int1 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9799()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder2.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("pP");
      int int0 = strBuilder3.indexOf(strMatcher0, 0);
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder7 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder7.toCharArray();
      Writer writer0 = strBuilder7.asWriter();
      StrBuilder strBuilder8 = strBuilder0.append('V');
      StrBuilder strBuilder9 = strBuilder4.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      StrBuilder strBuilder11 = strBuilder7.deleteFirst("Invalid offset: ");
      String string0 = strBuilder2.getNullText();
      int int1 = StrBuilder.CAPACITY;
      StrBuilder strBuilder12 = new StrBuilder(0);
      StrBuilder strBuilder13 = strBuilder7.insert(0, 867.368F);
      boolean boolean1 = strBuilder11.contains("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10398()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder3 = strBuilder1.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write("P");
      boolean boolean0 = strBuilder1.contains(strMatcher0);
      StrBuilder strBuilder4 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder5 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder5.toCharArray();
      StrBuilder strBuilder6 = strBuilder5.append(strBuilder3);
      StrBuilder strBuilder7 = strBuilder0.append('V');
      StrBuilder strBuilder8 = strBuilder3.appendNewLine();
      StrBuilder strBuilder9 = strBuilder8.reverse();
      StrBuilder strBuilder10 = strBuilder5.deleteFirst("Invalid offset: ");
      StrBuilder strBuilder11 = strBuilder3.deleteFirst("P");
      String string0 = strBuilder3.getNullText();
      int int0 = strBuilder8.hashCode();
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // length must be valid
      strBuilder1.append(stringBuffer0, 0, 1833);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9072()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('L');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder strBuilder4 = strBuilder2.append(0.0);
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit");
      StrBuilder strBuilder6 = new StrBuilder("Invalid offset: ");
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.append('L');
      StrBuilder strBuilder8 = strBuilder6.insert(0, false);
      StrBuilder strBuilder9 = strBuilder3.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      String string0 = strBuilder10.rightString(0);
      StrBuilder strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ");
      boolean boolean1 = strBuilder1.contains("awt.toolkit");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder5.substring(301, (-181));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9526()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.home");
      StrBuilder strBuilder1 = strBuilder0.append("user.home");
      char char0 = 'V';
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder2 = strBuilder1.replaceAll(strMatcher0, "user.home");
      StrBuilder strBuilder3 = strBuilder0.insert(0, "user.home");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrBuilder strBuilder4 = strBuilder0.append((double) 'V');
      strBuilder_StrBuilderWriter0.write("user.home");
      boolean boolean0 = strBuilder1.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "user.home");
      StrBuilder strBuilder6 = new StrBuilder((-2325));
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.append('V');
      StrBuilder strBuilder8 = strBuilder3.appendNewLine();
      StrBuilder strBuilder9 = strBuilder8.reverse();
      StrBuilder strBuilder10 = strBuilder6.deleteFirst("Invalid offset: ");
      String string0 = strBuilder0.getNullText();
      StrBuilder strBuilder11 = new StrBuilder();
      StrBuilder strBuilder12 = strBuilder6.insert(0, 867.368F);
      boolean boolean1 = strBuilder10.contains("");
      int int0 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.substring(1518, 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8960()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("9AWqAamdx");
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      boolean boolean0 = strBuilder0.contains(strMatcher0);
      String string0 = "Invalid offset: ";
      StrBuilder strBuilder1 = strBuilder0.replaceAll("end < start", "I ]%QUkVo");
      int int0 = 2297;
      StrBuilder strBuilder2 = new StrBuilder(2297);
      char[] charArray0 = strBuilder2.toCharArray();
      StrBuilder strBuilder3 = new StrBuilder("end < start");
      StrBuilder strBuilder4 = strBuilder3.append('>');
      StrBuilder strBuilder5 = strBuilder0.appendNewLine();
      StrBuilder strBuilder6 = strBuilder0.reverse();
      StrBuilder strBuilder7 = strBuilder5.deleteFirst("Invalid offset: ");
      String string1 = strBuilder6.getNullText();
      StrBuilder strBuilder8 = strBuilder4.deleteAll_original("I ]%QUkVo");
      StrBuilder strBuilder9 = new StrBuilder(393);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -653
      strBuilder0.insert((-653), (float) 393);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6183()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('L');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder strBuilder4 = strBuilder2.append(0.0);
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("awt.toolkit", "awt.toolkit");
      StrBuilder strBuilder6 = new StrBuilder("awt.toolkit");
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.deleteAll(">JO.&sv|=");
      StrBuilder strBuilder8 = strBuilder0.append('L');
      StrBuilder strBuilder9 = strBuilder6.insert(0, false);
      StrBuilder strBuilder10 = strBuilder3.appendNewLine();
      StrBuilder strBuilder11 = strBuilder10.reverse();
      String string0 = strBuilder11.rightString(0);
      StrBuilder strBuilder12 = strBuilder6.deleteFirst("awt.toolkit");
      StrBuilder strBuilder13 = strBuilder12.deleteAll("awt.toolkit");
      StrBuilder strBuilder14 = strBuilder10.replaceAll('y', 'y');
      StrBuilder strBuilder15 = strBuilder0.replaceAll('L', ',');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2108
      strBuilder10.insert((-2108), 'L');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5191()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('L');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder strBuilder4 = strBuilder2.append(0.0);
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit");
      StrBuilder strBuilder6 = new StrBuilder("Invalid offset: ");
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.append('L');
      StrBuilder strBuilder8 = strBuilder6.insert(0, false);
      StrBuilder strBuilder9 = strBuilder3.appendNewLine();
      StrBuilder strBuilder10 = strBuilder9.reverse();
      String string0 = strBuilder10.rightString(0);
      StrBuilder strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ");
      StrBuilder strBuilder12 = strBuilder11.deleteAll("awt.toolkit");
      StrBuilder strBuilder13 = strBuilder9.replaceAll('y', 'y');
      StrBuilder strBuilder14 = strBuilder0.replaceAll('L', ',');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2108
      strBuilder9.insert((-2108), 'L');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4478()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('L');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write(0);
      StrBuilder strBuilder4 = strBuilder2.append(0.0);
      strBuilder_StrBuilderWriter0.write("");
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit");
      StrBuilder strBuilder6 = new StrBuilder("Invalid offset: ");
      char[] charArray0 = strBuilder6.toCharArray();
      StrBuilder strBuilder7 = strBuilder0.append('L');
      StrBuilder strBuilder8 = strBuilder6.minimizeCapacity();
      StrBuilder strBuilder9 = strBuilder3.appendNewLine();
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 76
      strBuilder5.insert((int) 'L', 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3658()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(1769, 1769, '5');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      int int0 = strBuilder0.indexOf("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      char[] charArray0 = strBuilder0.toCharArray();
      StrBuilder strBuilder2 = strBuilder0.append('5');
      StrBuilder strBuilder3 = strBuilder2.appendNewLine();
      StrBuilder strBuilder4 = strBuilder2.reverse();
      StrBuilder strBuilder5 = strBuilder4.deleteFirst("x");
      StrBuilder strBuilder6 = strBuilder2.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder6.new StrBuilderReader();
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder7 = strBuilder6.replaceAll('M', 'M');
      StrBuilder strBuilder8 = strBuilder4.replaceAll('L', 'M');
      char[] charArray1 = new char[4];
      charArray1[0] = '8';
      charArray1[1] = '5';
      charArray1[2] = '5';
      charArray1[3] = '8';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderReader0.read(charArray1, 519, 479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1663()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("WI5>O&d5t&|uBpQzLJt", "");
      StrBuilder strBuilder3 = new StrBuilder((-1889));
      String string0 = strBuilder2.getNullText();
      int int0 = strBuilder0.hashCode();
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.appendNewLine();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 194
      strBuilder5.insert(194, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test80()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("1.2");
      StrBuilder strBuilder1 = strBuilder0.clear();
      String string0 = strBuilder1.midString(3, 1365);
      StrBuilder strBuilder2 = new StrBuilder((String) null);
      StrBuilder strBuilder3 = strBuilder0.append(strBuilder2);
      char[] charArray0 = new char[6];
      charArray0[0] = '{';
      charArray0[1] = 'N';
      char[] charArray1 = new char[2];
      charArray1[0] = 'N';
      charArray1[1] = '{';
      StrBuilder strBuilder4 = strBuilder3.append(charArray1);
      charArray0[2] = '<';
      charArray0[3] = 'n';
      charArray0[4] = '4';
      charArray0[5] = '|';
      StrBuilder strBuilder5 = strBuilder3.append(charArray0);
      StrBuilder strBuilder6 = strBuilder5.replaceAll_original("1.2", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2765
      strBuilder4.insert(2765, (-1860L));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test54()  throws Throwable  {
    try {
      String string0 = "awt.toolkit";
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll(strMatcher0, "awt.toolkit");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write(0);
      StrBuilder strBuilder5 = strBuilder2.append(0.0);
      String string1 = "";
      strBuilder_StrBuilderWriter0.write("");
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2325
      strBuilder1.charAt((-2325));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test34()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("_6MU");
      int int0 = (-747);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -747
      strBuilder0.deleteCharAt((-747));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.clear();
      String string0 = "F=%~x{j0}}Z";
      StrBuilder strBuilder2 = strBuilder1.append(true);
      char[] charArray0 = new char[2];
      charArray0[0] = '\'';
      charArray0[1] = '!';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("F=%~x{j0}}Z");
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 3013);
      int int1 = 715;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 715
      strBuilder2.insert(715, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      String string0 = "awt.toolkit";
      StrBuilder strBuilder0 = new StrBuilder("awt.toolkit");
      StrBuilder strBuilder1 = strBuilder0.append("awt.toolkit");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst('V');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder3 = strBuilder1.replaceAll(strMatcher0, "awt.toolkit");
      StrBuilder strBuilder4 = strBuilder2.insert(0, "awt.toolkit");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write(0);
      StrBuilder strBuilder5 = strBuilder2.append(0.0);
      String string1 = "";
      strBuilder_StrBuilderWriter0.write("");
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2325
      strBuilder1.charAt((-2325));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7413()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("4.0");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = new StrBuilder("4.0");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadRight(0, (-815), 'x');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[3];
      charArray0[1] = 'W';
      charArray0[2] = 'u';
      char[] charArray1 = strBuilder2.toCharArray(0, 0);
      StrBuilder strBuilder5 = strBuilder2.insert(0, charArray0);
      StrBuilder strBuilder6 = strBuilder2.deleteFirst("lI'9");
      StrBuilder strBuilder7 = strBuilder0.deleteAll("user.dir");
      StrBuilder strBuilder8 = new StrBuilder("^Qq?");
      StrBuilder strBuilder9 = new StrBuilder(117);
      Object object1 = strBuilder_StrBuilderTokenizer0.next();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder1.insert(117, (Object) "\u0000Wu4.0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7299()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("4.0");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = new StrBuilder("4.0");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("lI'9");
      StrBuilder strBuilder3 = new StrBuilder(0);
      String string0 = "-Q>XoCSY3'H$7HNww#'";
      StrBuilder strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder3.trim();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[3];
      charArray0[0] = 'R';
      charArray0[1] = 'W';
      charArray0[2] = 'u';
      StrBuilder strBuilder6 = strBuilder4.insert(0, charArray0);
      StrBuilder strBuilder7 = strBuilder4.deleteFirst("lI'9");
      StrBuilder strBuilder8 = strBuilder0.deleteAll("user.dir");
      StrBuilder strBuilder9 = new StrBuilder("^Qq?");
      StrBuilder strBuilder10 = new StrBuilder(117);
      Object object1 = strBuilder_StrBuilderTokenizer0.next();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder1.insert(117, (Object) "4.0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6732()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("4.0");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = new StrBuilder("4.0");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("lI'9");
      StrBuilder strBuilder3 = new StrBuilder(0);
      StrBuilder strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder3.trim();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[3];
      charArray0[0] = 'R';
      charArray0[1] = 'W';
      charArray0[2] = 'u';
      StrBuilder strBuilder6 = strBuilder4.insert(0, charArray0);
      StrBuilder strBuilder7 = strBuilder4.deleteFirst("lI'9");
      StrBuilder strBuilder8 = strBuilder0.deleteAll("user.dir");
      StrBuilder strBuilder9 = new StrBuilder("^Qq?");
      StrBuilder strBuilder10 = new StrBuilder(117);
      Object object1 = strBuilder_StrBuilderTokenizer0.next();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder1.insert(117, (Object) "4.0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4099()  throws Throwable  {
    try {
      String string0 = "AIX";
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("", "AIX");
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, "");
      StrBuilder strBuilder3 = strBuilder0.append("pLOi^3^1~g?:r");
      StrBuilder strBuilder4 = strBuilder0.append("1k");
      int int0 = strBuilder2.indexOf("1k");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2956
      strBuilder4.insert((-2956), (char[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2994()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("4.0");
      int int0 = 42;
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(42, 45, 'R');
      StrBuilder strBuilder2 = new StrBuilder();
      String string0 = null;
      StrBuilder strBuilder3 = strBuilder2.deleteAll_original((String) null);
      StrBuilder strBuilder4 = new StrBuilder((-1860));
      String string1 = "`";
      StrBuilder strBuilder5 = strBuilder1.replaceAll("`", (String) null);
      StrBuilder strBuilder6 = new StrBuilder((-295));
      StrBuilder strBuilder7 = strBuilder6.trim();
      Writer writer0 = strBuilder5.asWriter();
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 101
      strBuilder3.insert(101, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2328()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrMatcher");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("org.apache.commons.lang.text.StrMatcher", "org.apache.commons.lang.text.StrMatcher");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2509
      strBuilder1.insert(2509, 'k');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test741()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrMatcher strMatcher0 = StrMatcher.spaceMatcher();
      String string0 = "";
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(34, 34, '9');
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("");
      StrBuilder strBuilder3 = strBuilder2.append('9');
      StrBuilder strBuilder4 = strBuilder2.replaceAll("os.version", "");
      StrBuilder strBuilder5 = strBuilder4.trim();
      Writer writer0 = strBuilder1.asWriter();
      char char0 = strBuilder0.charAt(34);
      int int0 = 572;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 572
      strBuilder0.insert(572, "HBc-P");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test522()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("SeO<;gZ{A8aw28\"xw");
      char[] charArray0 = new char[5];
      StrBuilder strBuilder1 = strBuilder0.append((-1.0F));
      strBuilder1.validateIndex(15);
      StrBuilder strBuilder2 = new StrBuilder((String) null);
      int int0 = strBuilder2.indexOf((String) null);
      StrBuilder strBuilder3 = new StrBuilder("v9<>v3DF'&T.Mtp7Ef");
      int int1 = (-667);
      StrBuilder strBuilder4 = new StrBuilder((-1));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder4.append(strBuilder0, (-667), 14);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test68()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.version");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 0, '!');
      StrBuilder strBuilder2 = strBuilder0.append(1.0F);
      strBuilder2.validateIndex(0);
      int int0 = strBuilder1.indexOf("*8]Qeb[6/>69?g|;:p");
      char[] charArray0 = new char[5];
      charArray0[0] = '!';
      charArray0[1] = '!';
      charArray0[2] = '!';
      charArray0[3] = '!';
      charArray0[4] = '!';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 273
      strBuilder2.insert(273, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test46()  throws Throwable  {
    try {
      String string0 = "l[3N6%n\"1X(#Hf";
      StrBuilder strBuilder0 = new StrBuilder("l[3N6%n\"1X(#Hf");
      StrBuilder strBuilder1 = strBuilder0.append("l[3N6%n\"1X(#Hf");
      StrBuilder strBuilder2 = strBuilder1.replaceAll_original("", "</KdjIP");
      boolean boolean0 = strBuilder0.contains("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder3 = strBuilder0.setNullText("l[3N6%n\"1X(#Hf");
      StrMatcher strMatcher0 = StrMatcher.singleQuoteMatcher();
      int int0 = strBuilder3.indexOf(strMatcher0, (-1646));
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      StrBuilder strBuilder4 = strBuilder3.replaceFirst((StrMatcher) strMatcher_StringMatcher0, "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1646
      strBuilder4.charAt((-1646));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test26()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      String string0 = "'(`d";
      StrBuilder strBuilder1 = strBuilder0.replaceAll("'(`d", "AIX");
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrBuilder strBuilder2 = strBuilder1.appendWithSeparators((Iterator) strTokenizer0, "@RZ1:Eiw=K&\"eC ");
      int int0 = strBuilder0.lastIndexOf((StrMatcher) null, (-2626));
      char char0 = 'u';
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadLeft((Object) strBuilder1, 116, '\"');
      boolean boolean0 = strBuilder0.contains('u');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -633
      strBuilder0.validateRange((-633), (-2626));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test26()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      String string0 = "'(`d";
      StrBuilder strBuilder1 = strBuilder0.replaceAll("'(`d", "AIX");
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrBuilder strBuilder2 = strBuilder1.appendWithSeparators((Iterator) strTokenizer0, "@RZ1:Eiw=K&\"eC ");
      int int0 = strBuilder0.lastIndexOf((StrMatcher) null, (-2626));
      char char0 = 'u';
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadLeft((Object) strBuilder1, 116, '\"');
      boolean boolean0 = strBuilder0.contains('u');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -633
      strBuilder0.validateRange((-633), (-2626));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3521()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.timezone");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder2 = strBuilder1.insert(0, "/nd)Ppf.%0W^'X~u");
      StrBuilder strBuilder3 = strBuilder2.deleteAll("");
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadLeft((Object) "user.timezone", 2021, 'Y');
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      int int0 = strBuilder1.indexOf("0I[aA:PT");
      StrBuilder strBuilder5 = new StrBuilder((-290));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", ", Length: 0");
      boolean boolean0 = strBuilder1.startsWith(", Length: 0");
      StrBuilder strBuilder7 = new StrBuilder((-290));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 57
      strBuilder7.insert(57, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1319()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      StrBuilder strBuilder2 = new StrBuilder('`');
      StrMatcher.TrimMatcher strMatcher_TrimMatcher0 = new StrMatcher.TrimMatcher();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("java.specification.name");
      boolean boolean0 = strBuilder2.contains((StrMatcher) strMatcher_StringMatcher0);
      StrBuilder strBuilder3 = strBuilder2.deleteAll("java.specification.name");
      StrBuilder strBuilder4 = new StrBuilder(0);
      StrBuilder strBuilder5 = new StrBuilder("");
      Reader reader0 = strBuilder5.asReader();
      StrBuilder strBuilder6 = strBuilder2.insert(0, (-2926.5412381209));
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder4.append(strBuilder8, (-463), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1258()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder0;
      objectArray0[1] = (Object) strBuilder0;
      objectArray0[2] = (Object) "java.specification.name";
      StrBuilder strBuilder2 = new StrBuilder("java.specification.name");
      StrBuilder strBuilder3 = strBuilder2.appendWithSeparators(objectArray0, "");
      StrBuilder strBuilder4 = strBuilder1.appendWithSeparators(objectArray0, "{cF~V-w&`4x_");
      StrBuilder strBuilder5 = strBuilder3.replaceAll_original("java.specification.name", "F/:)?/L(+");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2667
      strBuilder2.deleteCharAt(2667);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1163()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("user.timezone");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      int int0 = 0;
      StrBuilder strBuilder2 = strBuilder1.insert(0, "/nd)Ppf.%0W^'X~u");
      int int1 = 2021;
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadLeft((Object) "user.timezone", 2021, 'Y');
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      int int2 = strBuilder1.indexOf("0I[aA:PT");
      StrBuilder strBuilder4 = new StrBuilder((-290));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      long long0 = strBuilder_StrBuilderReader0.skip(44L);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 57
      strBuilder4.insert(57, 44L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test883()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder0;
      objectArray0[1] = (Object) strBuilder0;
      objectArray0[2] = (Object) "java.specification.name";
      objectArray0[3] = (Object) strBuilder1;
      objectArray0[4] = (Object) strBuilder0;
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "java.specification.name");
      StrBuilder strBuilder3 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder", "org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder4 = strBuilder1.deleteCharAt(21);
      StrBuilder strBuilder5 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrBuilder", "Windows");
      StrBuilder strBuilder6 = new StrBuilder("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.substring(2667, 2667);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test631()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      int int0 = 4173;
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y');
      boolean boolean0 = strBuilder0.startsWith("1.3");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrMatcher strMatcher0 = StrMatcher.stringMatcher("1.3");
      StrBuilder strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3");
      StrBuilder strBuilder3 = strBuilder1.deleteCharAt(48);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter1.flush();
      StrBuilder strBuilder4 = strBuilder2.deleteFirst("1.3");
      String string0 = "~)<gmznV";
      StrBuilder strBuilder5 = strBuilder0.replaceAll_original("~)<gmznV", "1.3");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.toCharArray(4173, 1164);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      int int0 = 108;
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      char[] charArray0 = new char[6];
      charArray0[0] = '`';
      charArray0[1] = 'Q';
      charArray0[2] = ']';
      charArray0[3] = 'Y';
      charArray0[4] = 'o';
      charArray0[5] = '/';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5070
      strBuilder1.getChars(108, 5070, charArray0, 108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test883()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder0;
      objectArray0[1] = (Object) strBuilder0;
      objectArray0[2] = (Object) "java.specification.name";
      objectArray0[3] = (Object) strBuilder1;
      objectArray0[4] = (Object) strBuilder0;
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "java.specification.name");
      StrBuilder strBuilder3 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder", "org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder4 = strBuilder1.deleteCharAt(21);
      StrBuilder strBuilder5 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrBuilder", "Windows");
      StrBuilder strBuilder6 = new StrBuilder("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.substring(2667, 2667);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test631()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      int int0 = 4173;
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y');
      boolean boolean0 = strBuilder0.startsWith("1.3");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrMatcher strMatcher0 = StrMatcher.stringMatcher("1.3");
      StrBuilder strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3");
      StrBuilder strBuilder3 = strBuilder1.deleteCharAt(48);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter1.flush();
      StrBuilder strBuilder4 = strBuilder2.deleteFirst("1.3");
      String string0 = "~)<gmznV";
      StrBuilder strBuilder5 = strBuilder0.replaceAll_original("~)<gmznV", "1.3");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.toCharArray(4173, 1164);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.specification.name");
      int int0 = 108;
      StrBuilder strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name");
      char[] charArray0 = new char[6];
      charArray0[0] = '`';
      charArray0[1] = 'Q';
      charArray0[2] = ']';
      charArray0[3] = 'Y';
      charArray0[4] = 'o';
      charArray0[5] = '/';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5070
      strBuilder1.getChars(108, 5070, charArray0, 108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6966()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader1 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char char0 = '(';
      int int1 = strBuilder_StrBuilderReader1.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6739()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.ommons.lang.text.StrTokeizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      charArray0[5] = '(';
      String string0 = strBuilder2.substring(32);
      StrBuilder strBuilder3 = new StrBuilder("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder0.replaceAll("", "okeizer");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1676
      strBuilder1.insert((-1676), charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6563()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      StrBuilder strBuilder3 = new StrBuilder((-977));
      StrBuilder strBuilder4 = strBuilder0.append(43);
      StrBuilder strBuilder5 = strBuilder3.deleteAll("");
      int int1 = strBuilder1.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrTokenizer", "w~=s;uW");
      StrBuilder strBuilder7 = new StrBuilder((-1));
      StrBuilder strBuilder8 = strBuilder5.replaceAll("dJy~(N~sV\u0002 P,u'I>", "[Defects4J_BugReport_Violation]");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("", (-501), 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6012()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(114);
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1146
      strBuilder7.insert(1146, 383);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test914()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1990));
      char char0 = 'A';
      char char1 = 'y';
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder strBuilder2 = strBuilder1.replaceAll("", "length must be valid");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.delete(3, 1122);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2559()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = strBuilder0.deleteAll("user.region");
      StrBuilder strBuilder4 = strBuilder1.deleteAll_original("1.1");
      StrBuilder strBuilder5 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder6 = new StrBuilder(32);
      StrBuilder strBuilder7 = strBuilder3.append((long) 32);
      StrBuilder strBuilder8 = new StrBuilder();
      StrBuilder strBuilder9 = new StrBuilder(18);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder9.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -560
      strBuilder7.insert((-560), (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2261()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = strBuilder0.deleteAll("user.region");
      StrBuilder strBuilder4 = strBuilder1.deleteAll_original("1.1");
      StrBuilder strBuilder5 = strBuilder3.deleteAll_original("user.region");
      StrBuilder strBuilder6 = strBuilder2.replaceAll("oAE:]e]eD2h,V?Tx", "JN\"B'n<H@/R%V{p");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append((long) 32);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder strBuilder10 = strBuilder9.replaceAll("En_K#l]+7Am+l|Tk", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder10.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder8.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("JN\"B'n<H@/R%V{p", 32, 34);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2235()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = strBuilder0.deleteAll("user.region");
      StrBuilder strBuilder4 = strBuilder3.deleteAll_original("1.1");
      StrBuilder strBuilder5 = strBuilder4.deleteAll("user.region");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder4.deleteAll("c{`&*)|FI;");
      StrBuilder strBuilder8 = strBuilder5.replaceAll("c{`&*)|FI;", "");
      StrBuilder strBuilder9 = new StrBuilder(57);
      StrBuilder strBuilder10 = new StrBuilder(57);
      StrBuilder strBuilder11 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrMatcher$CharMatcher", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder10.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrMatcher$CharMatcher", (-4133), 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1934()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = new StrBuilder(2458);
      StrBuilder strBuilder4 = strBuilder1.append((-2364));
      StrBuilder strBuilder5 = strBuilder2.deleteAll("', has a length less than 2");
      StrBuilder strBuilder6 = strBuilder5.deleteAll_original("1.1");
      StrBuilder strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "");
      StrBuilder strBuilder8 = new StrBuilder(32);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder strBuilder10 = strBuilder9.append((-2576L));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("user.region", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder7.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1883()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("s[5");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("s[5");
      StrBuilder strBuilder6 = strBuilder4.replaceAll("1.1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1339()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 102
      strBuilder8.insert(102, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2163()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2491()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`F");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder1 = strBuilder0.deleteAll("`F");
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder strBuilder3 = strBuilder0.append(32);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("`F");
      StrBuilder strBuilder5 = strBuilder2.deleteAll_original("1.1");
      StrBuilder strBuilder6 = strBuilder1.replaceAll((String) null, "`F");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append(0L);
      StrBuilder strBuilder9 = strBuilder2.replaceAll((String) null, "`F");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("`F", 32, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2403()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder2 = new StrBuilder(20);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrBuilder strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("~4}V{]");
      int int0 = 20;
      StrBuilder strBuilder5 = new StrBuilder(20);
      StrBuilder strBuilder6 = strBuilder2.append(3);
      int int1 = strBuilder2.lastIndexOf('1');
      StrBuilder strBuilder7 = strBuilder2.replaceAll(">", "");
      StrBuilder strBuilder8 = new StrBuilder(0);
      StrBuilder strBuilder9 = new StrBuilder("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3
      strBuilder9.charAt(3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test358()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader1 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader1.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2439()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("j");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("j");
      StrBuilder strBuilder6 = strBuilder4.replaceAll(".1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1670()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1470()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.ommons.lang.text.StrTokeizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("^]9o");
      String string0 = "org.apache.commons.lang.text.StrBuilder";
      StrBuilder strBuilder2 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrBuilder");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder2.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder3 = strBuilder0.deleteAll("RrSO");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder1.replaceAll("java.specification.version", "RrSO");
      StrBuilder strBuilder5 = new StrBuilder((-592));
      StrBuilder strBuilder6 = strBuilder2.replaceAll("", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter2 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter2.write("RrSO", (-2010), (-755));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1155()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.ommons.lang.text.StrTokeizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      int int0 = strBuilder1.indexOf("pHKe ");
      StrBuilder strBuilder2 = strBuilder1.reverse();
      Writer writer0 = strBuilder1.asWriter();
      StrBuilder strBuilder3 = strBuilder1.append('^');
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      StrBuilder strBuilder4 = strBuilder2.deleteAll(strMatcher0);
      StrBuilder strBuilder5 = strBuilder3.minimizeCapacity();
      StrBuilder strBuilder6 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder7 = strBuilder2.replaceAll_original("pHKe ", "pHKe ");
      StrBuilder strBuilder8 = strBuilder6.deleteAll('t');
      StrBuilder strBuilder9 = new StrBuilder("pHKe ");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder9.new StrBuilderWriter();
      char[] charArray0 = new char[4];
      charArray0[0] = '^';
      charArray0[1] = '^';
      charArray0[2] = 't';
      charArray0[3] = 't';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: -1
      strBuilder_StrBuilderWriter0.write(charArray0, (-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test711()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`6 ");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder1 = strBuilder0.deleteAll("`6 ");
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder strBuilder3 = strBuilder0.append(32);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("user.region");
      StrBuilder strBuilder5 = strBuilder2.deleteAll_original("1.1");
      StrBuilder strBuilder6 = strBuilder1.replaceAll((String) null, "user.region");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append(0L);
      StrBuilder strBuilder9 = strBuilder2.replaceAll((String) null, "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.region", 32, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test698()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      StrBuilder strBuilder3 = new StrBuilder((-977));
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder1.replaceAll("l", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 240
      strBuilder2.insert(240, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test633()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(114);
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 102
      strBuilder8.insert(102, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test218()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('\'');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getIgnoredMatcher();
      boolean boolean0 = strBuilder2.contains(strMatcher0);
      StrBuilder strBuilder3 = strBuilder1.replaceFirst("|h lZME_}W~, >", "|h lZME_}W~, >");
      StrBuilder strBuilder4 = strBuilder1.deleteAll((StrMatcher) strMatcher_CharMatcher0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4045
      strBuilder4.insert((-4045), 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2235()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = strBuilder0.deleteAll("user.region");
      StrBuilder strBuilder4 = strBuilder3.deleteAll_original("1.1");
      StrBuilder strBuilder5 = strBuilder4.deleteAll("user.region");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder4.deleteAll("c{`&*)|FI;");
      StrBuilder strBuilder8 = strBuilder5.replaceAll("c{`&*)|FI;", "");
      StrBuilder strBuilder9 = new StrBuilder(57);
      StrBuilder strBuilder10 = new StrBuilder(57);
      StrBuilder strBuilder11 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrMatcher$CharMatcher", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder10.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrMatcher$CharMatcher", (-4133), 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1934()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = new StrBuilder(2458);
      StrBuilder strBuilder4 = strBuilder1.append((-2364));
      StrBuilder strBuilder5 = strBuilder2.deleteAll("', has a length less than 2");
      StrBuilder strBuilder6 = strBuilder5.deleteAll_original("1.1");
      StrBuilder strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "");
      StrBuilder strBuilder8 = new StrBuilder(32);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder strBuilder10 = strBuilder9.append((-2576L));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("user.region", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder7.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1883()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("s[5");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("s[5");
      StrBuilder strBuilder6 = strBuilder4.replaceAll("1.1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1339()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 102
      strBuilder8.insert(102, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2163()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2491()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`F");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder1 = strBuilder0.deleteAll("`F");
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder strBuilder3 = strBuilder0.append(32);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("`F");
      StrBuilder strBuilder5 = strBuilder2.deleteAll_original("1.1");
      StrBuilder strBuilder6 = strBuilder1.replaceAll((String) null, "`F");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append(0L);
      StrBuilder strBuilder9 = strBuilder2.replaceAll((String) null, "`F");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("`F", 32, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2403()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder2 = new StrBuilder(20);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrBuilder strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("~4}V{]");
      int int0 = 20;
      StrBuilder strBuilder5 = new StrBuilder(20);
      StrBuilder strBuilder6 = strBuilder2.append(3);
      int int1 = strBuilder2.lastIndexOf('1');
      StrBuilder strBuilder7 = strBuilder2.replaceAll(">", "");
      StrBuilder strBuilder8 = new StrBuilder(0);
      StrBuilder strBuilder9 = new StrBuilder("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3
      strBuilder9.charAt(3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test358()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader1 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader1.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2439()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("j");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("j");
      StrBuilder strBuilder6 = strBuilder4.replaceAll(".1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1670()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1934()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = new StrBuilder(2458);
      StrBuilder strBuilder4 = strBuilder1.append((-2364));
      StrBuilder strBuilder5 = strBuilder2.deleteAll("', has a length less than 2");
      StrBuilder strBuilder6 = strBuilder5.deleteAll_original("1.1");
      StrBuilder strBuilder7 = strBuilder3.replaceAll("', has a length less than 2", "");
      StrBuilder strBuilder8 = new StrBuilder(32);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder strBuilder10 = strBuilder9.append((-2576L));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("user.region", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder7.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("org.apache.commons.lang.text.StrBuilder", (-165), (-165));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1883()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("s[5");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("s[5");
      StrBuilder strBuilder6 = strBuilder4.replaceAll("1.1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1339()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 102
      strBuilder8.insert(102, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2163()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    }

public void test2491()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`F");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder1 = strBuilder0.deleteAll("`F");
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder strBuilder3 = strBuilder0.append(32);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("`F");
      StrBuilder strBuilder5 = strBuilder2.deleteAll_original("1.1");
      StrBuilder strBuilder6 = strBuilder1.replaceAll((String) null, "`F");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append(0L);
      StrBuilder strBuilder9 = strBuilder2.replaceAll((String) null, "`F");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("`F", 32, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2403()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder2 = new StrBuilder(20);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrBuilder strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("~4}V{]");
      int int0 = 20;
      StrBuilder strBuilder5 = new StrBuilder(20);
      StrBuilder strBuilder6 = strBuilder2.append(3);
      int int1 = strBuilder2.lastIndexOf('1');
      StrBuilder strBuilder7 = strBuilder2.replaceAll(">", "");
      StrBuilder strBuilder8 = new StrBuilder(0);
      StrBuilder strBuilder9 = new StrBuilder("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3
      strBuilder9.charAt(3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test358()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader1 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader1.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2439()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("j");
      StrBuilder strBuilder4 = strBuilder3.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder0.deleteAll_original("j");
      StrBuilder strBuilder6 = strBuilder4.replaceAll(".1", "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder7 = new StrBuilder("length must be valid");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder7.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.timezone", 23, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1670()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      String string0 = strBuilder0.midString((-1210), 39);
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder1.append(32);
      StrBuilder strBuilder7 = strBuilder4.deleteAll("org.apache.commons.lang.text.StrTokeniz");
      StrBuilder strBuilder8 = new StrBuilder("H.0");
      int int2 = strBuilder8.lastIndexOf('#');
      StrBuilder strBuilder9 = strBuilder0.replaceAll("", "OK[N&<n\"SS>}Ur");
      StrBuilder strBuilder10 = new StrBuilder((-1958));
      StrBuilder strBuilder11 = strBuilder6.replaceAll("4-sv/eeFCo>|", "4-sv/eeFCo>|");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("J@b", 174, 39);
    }

public void test1470()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.ommons.lang.text.StrTokeizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("^]9o");
      String string0 = "org.apache.commons.lang.text.StrBuilder";
      StrBuilder strBuilder2 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrBuilder");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder2.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder3 = strBuilder0.deleteAll("RrSO");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder1.replaceAll("java.specification.version", "RrSO");
      StrBuilder strBuilder5 = new StrBuilder((-592));
      StrBuilder strBuilder6 = strBuilder2.replaceAll("", "");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder2.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter2 = strBuilder4.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter2.write("RrSO", (-2010), (-755));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test711()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`6 ");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder1 = strBuilder0.deleteAll("`6 ");
      StrBuilder strBuilder2 = new StrBuilder(32);
      StrBuilder strBuilder3 = strBuilder0.append(32);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("user.region");
      StrBuilder strBuilder5 = strBuilder2.deleteAll_original("1.1");
      StrBuilder strBuilder6 = strBuilder1.replaceAll((String) null, "user.region");
      StrBuilder strBuilder7 = new StrBuilder(32);
      StrBuilder strBuilder8 = strBuilder7.append(0L);
      StrBuilder strBuilder9 = strBuilder2.replaceAll((String) null, "user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder3.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter1.write("user.region", 32, 9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test698()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      StrBuilder strBuilder3 = new StrBuilder((-977));
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder1.replaceAll("l", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 240
      strBuilder2.insert(240, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test633()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.getContent();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("");
      char[] charArray0 = new char[5];
      charArray0[0] = 'M';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      char[] charArray1 = strBuilder4.getChars(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(114);
      int int1 = strBuilder0.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder7 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder8 = strBuilder4.replaceAll("4.1", "LVO]mc|(BW VEB");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 102
      strBuilder8.insert(102, charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      StrBuilder strBuilder3 = new StrBuilder((-977));
      StrBuilder strBuilder4 = strBuilder0.append(43);
      StrBuilder strBuilder5 = strBuilder3.deleteAll("");
      int int1 = strBuilder1.lastIndexOf('(');
      StrBuilder strBuilder6 = strBuilder2.replaceAll("org.apache.commons.lang.text.StrTokenizer", "w~=s;uW");
      StrBuilder strBuilder7 = new StrBuilder((-1));
      StrBuilder strBuilder8 = strBuilder5.replaceAll("dJy~(N~sV\u0002 P,u'I>", "[Defects4J_BugReport_Violation]");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("", (-501), 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.ommons.lang.text.StrTokeizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      char[] charArray0 = new char[6];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = '(';
      charArray0[4] = '(';
      charArray0[5] = '(';
      String string0 = strBuilder2.substring(32);
      StrBuilder strBuilder3 = new StrBuilder("[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder4 = strBuilder0.replaceAll("", "okeizer");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1676
      strBuilder1.insert((-1676), charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrTokenizer");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("length must be valid");
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader1 = strBuilder0.new StrBuilderReader();
      int int0 = StrBuilder.CAPACITY;
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      int int1 = strBuilder_StrBuilderReader1.read();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder3.replaceAll("org.apache.commons.lang.text.StrBuilder", "");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, (float) 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4056()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder3 = strBuilder2.append(102);
      StrBuilder strBuilder4 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      boolean boolean0 = strBuilder0.contains("java.awt.fonts");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.replaceAll((StrMatcher) strMatcher_CharMatcher0, "[hZ7+mh\u0004K");
      StrBuilder strBuilder7 = strBuilder0.deleteAll("java.awt.fonts");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 119
      strBuilder1.insert(119, (Object) strBuilder1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3858()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      boolean boolean0 = strBuilder0.contains("java.awt.fonts");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      String string0 = "_6TGb/zm0P~Hw";
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.replaceAll((StrMatcher) strMatcher_CharMatcher0, "[hZ7+mh\u0004K");
      StrBuilder strBuilder6 = strBuilder0.deleteAll("java.awt.fonts");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 119
      strBuilder1.insert(119, (Object) strBuilder1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3844()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("javaawt.fonts");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("javaawt.fonts", "java.vm.specification.vendor");
      Reader reader0 = strBuilder1.asReader();
      StrBuilder strBuilder2 = new StrBuilder();
      String string0 = "BV@D_32";
      boolean boolean0 = strBuilder2.contains("BV@D_32");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrTokenizer strTokenizer1 = StrTokenizer.getCSVInstance("ptefPg-`hzxWRDX");
      StrBuilder strBuilder3 = strBuilder0.appendWithSeparators((Iterator) strTokenizer1, "mMg*u9I~NPU%Fu;n\"t`");
      StrBuilder strBuilder4 = strBuilder3.appendNewLine();
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder2.replaceAll((StrMatcher) strMatcher_CharMatcher0, "");
      StrBuilder strBuilder7 = strBuilder2.deleteAll("BV@D_32");
      StrBuilder strBuilder8 = new StrBuilder();
      StrBuilder strBuilder9 = strBuilder7.appendFixedWidthPadRight((Object) strBuilder8, (-1510), '7');
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = strBuilder7.append((char[]) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5
      strBuilder8.deleteCharAt(5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3733()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder4 = new StrBuilder();
      boolean boolean0 = strBuilder4.contains("java.awt.fonts");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrBuilder strBuilder5 = strBuilder3.appendWithSeparators((Iterator) strTokenizer0, "_6TGb/zm0P~Hw");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder6.replaceAll((StrMatcher) strMatcher_CharMatcher0, "[hZ7+mh\u0004K");
      StrBuilder strBuilder8 = strBuilder4.deleteAll("java.awt.fonts");
      StrBuilder strBuilder9 = strBuilder0.replaceAll("java.awt.fonts", "4.1");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4086
      strBuilder4.validateIndex((-4086));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2703()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      boolean boolean0 = strBuilder0.contains("java.awt.fonts");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.replaceAll((StrMatcher) strMatcher_CharMatcher0, "[hZ7+mh\u0004K");
      StrBuilder strBuilder6 = strBuilder0.deleteAll("java.awt.fonts");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 119
      strBuilder1.insert(119, (Object) strBuilder1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2499()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder4 = new StrBuilder();
      boolean boolean0 = strBuilder4.contains("java.awt.fonts");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('7');
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance((char[]) null);
      StrBuilder strBuilder5 = strBuilder3.appendWithSeparators((Iterator) strTokenizer0, "_6TGb/zm0P~Hw");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder6.replaceAll((StrMatcher) strMatcher_CharMatcher0, "[hZ7+mh\u0004K");
      StrBuilder strBuilder8 = strBuilder4.deleteAll("java.awt.fonts");
      StrBuilder strBuilder9 = strBuilder2.appendFixedWidthPadRight((Object) "java.awt.fonts", (-1510), 'A');
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = strBuilder4.append((char[]) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2
      strBuilder8.deleteCharAt(2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8276()  throws Throwable  {
    try {
      String string0 = "$";
      StrBuilder strBuilder0 = new StrBuilder("$");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("$", "$");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 116
      strBuilder1.deleteCharAt(116);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1269()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      StrBuilder strBuilder1 = strBuilder0.append(2587);
      StrBuilder strBuilder2 = strBuilder0.replaceAll("java.awt.fonts", "HBWYtPtk]y");
      Reader reader0 = strBuilder1.asReader();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2472
      strBuilder2.insert(2472, (Object) strBuilder0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test478()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.awt.fonts");
      int int0 = 47;
      StrBuilder strBuilder1 = strBuilder0.append(47);
      StrBuilder strBuilder2 = strBuilder0.clear();
      StrBuilder strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts");
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1867
      strBuilder4.insert((-1867), (Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3182()  throws Throwable  {
    try {
      String string0 = "";
      StrBuilder strBuilder0 = new StrBuilder("");
      int int0 = 83;
      char[] charArray0 = new char[2];
      charArray0[0] = '4';
      StrMatcher strMatcher0 = null;
      StrBuilder strBuilder1 = strBuilder0.replaceFirst((StrMatcher) null, "os.arch");
      StrBuilder strBuilder2 = strBuilder1.deleteAll((StrMatcher) null);
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("T(L?smE-<+DYriGA");
      charArray0[1] = '{';
      int int1 = 1;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 83
      strBuilder0.insert(83, charArray0, 1, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1151()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(47);
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder1 = strBuilder0.append((-1L));
      Reader reader0 = strBuilder1.asReader();
      StrBuilder strBuilder2 = strBuilder0.deleteAll("startIndex must be valid");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2943
      strBuilder1.insert(2943, "startIndex must be valid");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test70()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("N&)zxc\"I}Tdi=9,Z", "Vx!ybk=][&FDom(|0[");
      int int0 = 786;
      Writer writer0 = strBuilder0.asWriter();
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance();
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, "");
      String string0 = strBuilder0.substring(0, 786);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.close();
      StrBuilder strBuilder3 = strBuilder0.replace(0, 0, "");
      StrBuilder strBuilder4 = strBuilder1.append(4252);
      Object[] objectArray0 = new Object[0];
      StrBuilder strBuilder5 = strBuilder0.appendWithSeparators(objectArray0, "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      char[] charArray0 = new char[7];
      charArray0[0] = 'S';
      charArray0[1] = 'D';
      charArray0[2] = 'k';
      charArray0[3] = '?';
      charArray0[4] = '`';
      charArray0[5] = '';
      charArray0[6] = '6';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2825
      strBuilder0.getChars((-2825), 0, charArray0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("N&)zxc\"I}Tdi=9,Z", "Vx!ybk=][&FDom(|0[");
      int int0 = 786;
      Writer writer0 = strBuilder0.asWriter();
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance();
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, "");
      String string0 = strBuilder0.substring(0, 786);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.close();
      StrBuilder strBuilder3 = strBuilder0.replace(0, 0, "");
      StrBuilder strBuilder4 = strBuilder1.append(4252);
      Object[] objectArray0 = new Object[0];
      StrBuilder strBuilder5 = strBuilder0.appendWithSeparators(objectArray0, "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      char[] charArray0 = new char[7];
      charArray0[0] = 'S';
      charArray0[1] = 'D';
      charArray0[2] = 'k';
      charArray0[3] = '?';
      charArray0[4] = '`';
      charArray0[5] = '';
      charArray0[6] = '6';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2825
      strBuilder0.getChars((-2825), 0, charArray0, 0);
    }

public void test1676()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder2 = strBuilder1.append((Object) strBuilder_StrBuilderTokenizer0);
      StrBuilder strBuilder3 = strBuilder1.replaceAll((String) null, "LI");
      Reader reader0 = strBuilder1.asReader();
      StrBuilder strBuilder4 = strBuilder2.replaceAll_original("end < start", "a3#K}'");
      strBuilder1.validateIndex(27);
      Writer writer0 = strBuilder1.asWriter();
      StrBuilder strBuilder5 = strBuilder3.appendFixedWidthPadRight(1773, 9, '!');
      StrBuilder strBuilder6 = strBuilder4.deleteAll_original("a3#K}

public void test1394()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder2 = strBuilder1.append((Object) strBuilder_StrBuilderTokenizer0);
      String string0 = "LI";
      StrBuilder strBuilder3 = strBuilder1.replaceAll((String) null, "LI");
      Reader reader0 = strBuilder1.asReader();
      StrBuilder strBuilder4 = strBuilder2.replaceAll_original("end < start", "a3#K}'");
      strBuilder1.validateIndex(27);
      Writer writer0 = strBuilder1.asWriter();
      StrBuilder strBuilder5 = strBuilder3.appendFixedWidthPadRight(1773, 9, '!');
      StrBuilder strBuilder6 = strBuilder4.deleteAll_original("a3#K}

public void test1722()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.deleteAll("F){LE[A\"n6/rU,_$s");
      StrBuilder strBuilder2 = new StrBuilder("F){LE[A\"n6/rU,_$s");
      StrBuilder strBuilder3 = strBuilder2.append((Object) "y-Q*w5:D");
      StrBuilder strBuilder4 = strBuilder3.replaceAll("AXUk", "y-Q*w5:D");
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder5 = strBuilder1.replaceAll_original("OS/2", "AXUk");
      strBuilder2.validateIndex(2);
      StrBuilder strBuilder6 = new StrBuilder(2);
      StrBuilder strBuilder7 = new StrBuilder();
      String string0 = strBuilder7.rightString(0);
      StrBuilder strBuilder8 = strBuilder1.replaceFirst("kn1g(!}A)Qb,*B)i@+@", "Caught a SecurityException reading the system property '");
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder7.append(stringBuffer0, 30, (-718));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1593()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrBuilder strBuilder1 = strBuilder0.append(false);
      StrBuilder strBuilder2 = strBuilder1.append(strBuilder0, 0, 0);
      StrBuilder strBuilder3 = strBuilder0.replaceAll_original((String) null, (String) null);
      char char0 = strBuilder1.charAt(0);
      StrBuilder strBuilder4 = strBuilder3.deleteFirst((String) null);
      int int0 = 13;
      StrBuilder strBuilder5 = strBuilder0.setLength(327);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder6 = strBuilder2.deleteAll("7B=0");
      String string0 = strBuilder1.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = null;
      strMatcher_StringMatcher0 = new StrMatcher.StringMatcher((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1852()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "#:LP");
      StrBuilder strBuilder1 = strBuilder0.append(503);
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("#:LP");
      int int0 = strBuilder2.length();
      StrBuilder strBuilder3 = strBuilder0.appendWithSeparators((Object[]) null, "");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("?!`");
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder4.append(charArray0);
      StrBuilder strBuilder6 = strBuilder3.deleteFirst("Bg056J");
      StrBuilder strBuilder7 = new StrBuilder((-2570));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.substring(982);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1659()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("StrTokenizer[not tokenized yet]");
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst("");
      int int0 = 862;
      StrBuilder strBuilder3 = strBuilder1.setLength(862);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder3.deleteAll("MNyIE)n]p&;bW}T");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1554
      strBuilder4.charAt(1554);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test683()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder2 = strBuilder1.append((Object) strBuilder_StrBuilderTokenizer0);
      StrBuilder strBuilder3 = strBuilder1.replaceAll((String) null, "LI");
      Reader reader0 = strBuilder1.asReader();
      StrBuilder strBuilder4 = strBuilder2.replaceAll_original("end < start", "a3#K}'");
      strBuilder1.validateIndex(27);
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.appendNewLine();
      String string0 = strBuilder3.rightString(0);
      StrBuilder strBuilder7 = strBuilder1.replaceFirst("?EYn`}

public void test618()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteAll("y-Q*w5:D");
      StrBuilder strBuilder2 = strBuilder1.append((Object) strBuilder0);
      StrBuilder strBuilder3 = strBuilder0.replaceAll("Bg056J", "#:LP");
      Reader reader0 = strBuilder0.asReader();
      StrBuilder strBuilder4 = strBuilder0.replaceAll_original("Bg056J", "end < start");
      strBuilder3.validateIndex(0);
      StrBuilder strBuilder5 = strBuilder3.appendNewLine();
      String string0 = strBuilder3.rightString(0);
      StrBuilder strBuilder6 = strBuilder1.replaceFirst("org.apache.commons.lang.text.StrBuilder", "3t@H4xv4UR[O65");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "y-Q*w5:D";
      StrBuilder strBuilder7 = strBuilder6.appendWithSeparators(objectArray0, "7=b5n+gX%");
      StrBuilder strBuilder8 = strBuilder4.deleteAll("#:LP");
      StrBuilder strBuilder9 = strBuilder5.deleteFirst("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder8.substring(92);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2199()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Y");
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      StrBuilder strBuilder1 = strBuilder0.append('D');
      int int0 = 52;
      StrBuilder strBuilder2 = strBuilder0.setLength(52);
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.deleteFirst("Y");
      StrBuilder strBuilder5 = strBuilder2.minimizeCapacity();
      char[] charArray0 = new char[1];
      charArray0[0] = 'D';
      strBuilder3.buffer = charArray0;
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("");
      int int1 = strBuilder3.indexOf(strMatcher0, 29);
      StringBuffer stringBuffer0 = new StringBuffer();
      StrMatcher strMatcher2 = StrMatcher.noneMatcher();
      StrBuilder strBuilder6 = new StrBuilder();
      int int2 = strBuilder6.lastIndexOf(strMatcher1);
      StrBuilder strBuilder7 = strBuilder0.replaceAll("ys", "Y");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder7.substring(52);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1597()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Y");
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      StrBuilder strBuilder1 = strBuilder0.append('D');
      StrBuilder strBuilder2 = strBuilder0.setLength(52);
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.deleteFirst("Y");
      StrBuilder strBuilder5 = strBuilder2.minimizeCapacity();
      char[] charArray0 = new char[1];
      charArray0[0] = 'D';
      strBuilder3.buffer = charArray0;
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("");
      int int0 = strBuilder3.indexOf(strMatcher0, 29);
      StringBuffer stringBuffer0 = new StringBuffer();
      StrMatcher strMatcher2 = StrMatcher.noneMatcher();
      StrBuilder strBuilder6 = new StrBuilder();
      int int1 = strBuilder6.lastIndexOf(strMatcher1);
      StrBuilder strBuilder7 = strBuilder0.replaceAll("ys", "Y");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder7.substring(52);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5359()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      int int0 = strBuilder0.indexOf("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("Invalid length: ", "mPDBKYz75rj2dUN");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("$.#<%jgZpf5_[3oZSP");
      StrMatcher strMatcher0 = StrMatcher.spaceMatcher();
      int int1 = 554;
      StrBuilder strBuilder4 = strBuilder1.replace(strMatcher0, "Z/8 Jl7$:S u", 0, 17, 114);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadLeft((-1), 0, '?');
      StrBuilder strBuilder6 = new StrBuilder("Z/8 Jl7$:S u");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder6.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer", 114, 554);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1327()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4");
      char[] charArray0 = new char[5];
      charArray0[0] = '';
      charArray0[1] = 'L';
      charArray0[2] = '';
      charArray0[3] = '';
      charArray0[4] = '';
      StrBuilder strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb");
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      int int0 = strBuilder3.lastIndexOf(strMatcher0, 3633);
      StringBuffer stringBuffer0 = strBuilder4.toStringBuffer();
      int int1 = strBuilder5.indexOf(strMatcher0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace(483, 3633, "hJ6fU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder3.append(false);
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder6.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder7 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder7.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1043()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int0 = 308;
      StrBuilder strBuilder1 = new StrBuilder(0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrBuilder strBuilder3 = strBuilder2.setLength(238);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("/JFc+P4mv");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv");
      StrBuilder strBuilder7 = new StrBuilder(833);
      String string0 = strBuilder5.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      String string1 = "z3M5LRK}O~1I";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.replace((StrMatcher) null, "z3M5LRK}O~1I", 20, 63, (-1649));
    }

public void test1107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder3.append(false);
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder6.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder7 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder7.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test49()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      char[] charArray0 = new char[0];
      StrBuilder strBuilder4 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder5 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder5.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder6 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder6.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7251()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher((String) null);
      int int0 = strBuilder0.indexOf((StrMatcher) strMatcher_NoMatcher0);
      StrBuilder strBuilder1 = new StrBuilder("4.1");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("4.1", "p|#0 Q.m$Z&%mb\"[08");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("p|#0 Q.m$Z&%mb\"[08");
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("4.1");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder4.substring(246);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3734()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int0 = strBuilder0.indexOf((StrMatcher) strMatcher_NoMatcher0);
      StrBuilder strBuilder1 = new StrBuilder("4.1");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("4.1", "p|#0 Q.m$Z&%mb\"[08");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("p|#0 Q.m$Z&%mb\"[08");
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("4.1");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder4.substring(246);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}