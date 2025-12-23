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

public void test4489()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      int int0 = strBuilder1.indexOf("java.endorsed.dirs", 4);
      StrBuilder strBuilder2 = new StrBuilder("UMix.dvCyUF}h~J]M3");
      StrBuilder strBuilder3 = strBuilder1.deleteFirst("java.endorsed.dirs");
      StrBuilder strBuilder4 = new StrBuilder(2662);
      StrBuilder strBuilder5 = new StrBuilder(58);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder1.append("java.endorsed.dirs", 2662, 1576);
    }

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

public void test238()  throws Throwable  {
    try {
      String string0 = "iE/)'sE1XUSC>2[x/d";
      StrBuilder strBuilder0 = new StrBuilder("iE/)'sE1XUSC>2[x/d");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d");
      int int0 = 5;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5
      strBuilder1.insert(5, '5');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      int int0 = 0;
      strBuilder0.validateIndex(0);
      StrBuilder strBuilder1 = strBuilder0.deleteAll("iE/)'sE1XUSC>2[x/d");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5
      strBuilder1.insert(5, '?');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9192()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst((String) null);
      StrBuilder strBuilder2 = strBuilder1.append((String) null);
      StrBuilder strBuilder3 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder4 = strBuilder2.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -214
      strBuilder0.insert((-214), 291L);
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

public void test9401()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst((String) null);
      Object object0 = new Object();
      Object object1 = new Object();
      int int0 = strBuilder1.indexOf("", (-472));
      StrBuilder strBuilder2 = strBuilder1.deleteAll((String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = 'd';
      charArray0[1] = '8';
      charArray0[2] = 'w';
      charArray0[3] = '~';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.replace(strMatcher0, "G!pV\"wC|Ao\"wc}-B>;N", 1, (-472), (-1));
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

public void test6791()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`FYUqIi3cPu2");
      StrBuilder strBuilder1 = strBuilder0.deleteAll("");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("`FYUqIi3cPu2");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      StrBuilder strBuilder3 = strBuilder1.replaceFirst("", ")=yN%r");
      strBuilder_StrBuilderReader0.reset();
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadLeft((Object) strBuilder_StrBuilderWriter0, 3171, '@');
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.append(strBuilder3);
      String string0 = strBuilder5.rightString((-1943));
      char[] charArray0 = strBuilder3.toCharArray();
      int int0 = strBuilder3.indexOf(")=yN%r");
      StrBuilder strBuilder7 = new StrBuilder("`FYUqIi3cPu2");
      boolean boolean0 = strBuilder6.contains('#');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1354
      strBuilder6.substring((-1354), 1421);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6471()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("`FYUqIi3cPu2");
      String string0 = "Invalid length: ";
      StrBuilder strBuilder1 = strBuilder0.deleteAll("Invalid length: ");
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("`FYUqIi3cPu2");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      char[] charArray0 = strBuilder2.toCharArray();
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder1.append((Object) strBuilder3);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder4.append(strBuilder3, 2, 2);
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

public void test6416()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteAll("1'OQ-ErL6qQq;9");
      StrBuilder strBuilder2 = new StrBuilder((-339));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 116
      strBuilder1.deleteCharAt(116);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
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

public void test8132()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=");
      StrBuilder strBuilder1 = new StrBuilder("<Zn&w~T@h^0wOZ+&R(=");
      StrBuilder strBuilder2 = strBuilder0.deleteAll((String) null);
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher("<Zn&w~T@h^0wOZ+&R(=");
      StrBuilder strBuilder3 = new StrBuilder("KV<");
      StrBuilder strBuilder4 = strBuilder2.deleteFirst("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      boolean boolean0 = strBuilder_StrBuilderReader0.ready();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder4.replace(710, 3860, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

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

public void test3285()  throws Throwable  {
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
      StrBuilder strBuilder6 = strBuilder5.deleteFirst("");
      boolean boolean0 = strBuilder4.startsWith("<Zn&w~T@h^0wOZ+&R(=");
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder7 = strBuilder5.insert(1, "fTu8^aMrD`t9m}");
      StrBuilder strBuilder8 = new StrBuilder(101);
      StrBuilder strBuilder9 = strBuilder8.minimizeCapacity();
      StringBuffer stringBuffer2 = new StringBuffer();
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = strBuilder1.append(stringBuffer2);
      StrBuilder strBuilder12 = strBuilder5.deleteFirst("<Zn&w~T@h^0wOZ+&R(=");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder11.new StrBuilderReader();
      boolean boolean1 = strBuilder_StrBuilderReader0.ready();
      char[] charArray0 = new char[6];
      charArray0[0] = '\"';
      charArray0[1] = 'S';
      charArray0[2] = 'f';
      charArray0[3] = '1';
      charArray0[4] = '+';
      charArray0[5] = 'w';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 101
      strBuilder12.append(charArray0, 101, 101);
    }

public void test2358()  throws Throwable  {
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
      char[] charArray0 = new char[3];
      charArray0[0] = '|';
      charArray0[1] = '_';
      charArray0[2] = '$';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1387
      strBuilder0.append(charArray0, 1387, 1387);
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

public void test996()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(661);
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Collection) linkedList0, "");
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      char[] charArray0 = new char[5];
      charArray0[0] = 'q';
      charArray0[1] = '&';
      charArray0[2] = '_';
      charArray0[3] = '&';
      charArray0[4] = '_';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      boolean boolean0 = strBuilder1.contains(strMatcher1);
      StrBuilder strBuilder2 = strBuilder0.setNewLineText("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder3 = strBuilder1.append(1118);
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadRight(97, 97, '_');
      StrBuilder strBuilder5 = strBuilder3.deleteAll("kCV=yCR~H[[14N@");
      StrBuilder strBuilder6 = strBuilder5.setLength(11);
      String string0 = strBuilder3.rightString(661);
      StrBuilder strBuilder7 = strBuilder2.append(11);
      StringBuffer stringBuffer0 = null;
      stringBuffer0 = new StringBuffer((-2419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10255()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("wv.ghb3");
      StrBuilder strBuilder1 = strBuilder0.append(0.0F);
      StrBuilder strBuilder2 = strBuilder0.append(0.0F);
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("wv.ghb3");
      StrBuilder strBuilder4 = strBuilder3.deleteAll("startIndex must be valid");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder3.new StrBuilderReader();
      int int0 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder5 = strBuilder4.setNewLineText("");
      StrBuilder strBuilder6 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 48
      strBuilder6.insert(48, (double) 0.0F);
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

public void test3144()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder2 = strBuilder0.append((StringBuffer) null, 22, 22);
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(7, 116, '\'');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      int int0 = strBuilder3.indexOf("");
      StrBuilder strBuilder4 = new StrBuilder("remove() is unsupported");
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher();
      StrMatcher strMatcher1 = StrMatcher.stringMatcher((String) null);
      int int1 = strBuilder4.lastIndexOf(strMatcher1);
      StrBuilder strBuilder5 = new StrBuilder(0);
      int int2 = strBuilder5.indexOf((String) null, 7);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), 0.0F);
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

public void test7279()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("SeO<;gZ{A8aw28\"xw");
      int int0 = strBuilder0.indexOf("SeO<;gZ{A8aw28\"xw");
      String string0 = null;
      int int1 = strBuilder0.indexOf((String) null);
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original((String) null);
      StrBuilder strBuilder2 = strBuilder1.deleteAll("");
      StrBuilder strBuilder3 = new StrBuilder((-1));
      StrBuilder strBuilder4 = new StrBuilder(" 7\"982T?");
      StrBuilder strBuilder5 = strBuilder4.append((double) (-1));
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder4.new StrBuilderWriter();
      char[] charArray0 = new char[6];
      charArray0[0] = 'w';
      charArray0[1] = 'K';
      StrBuilder strBuilder6 = new StrBuilder((String) null);
      StrBuilder strBuilder7 = strBuilder6.deleteFirst("3J`&/r}PY");
      StrBuilder strBuilder8 = strBuilder1.deleteAll("user.dir");
      StrBuilder strBuilder9 = new StrBuilder("8}*!^<J");
      StrBuilder strBuilder10 = new StrBuilder(0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2238
      strBuilder7.insert((-2238), (Object) "3J`&/r}PY");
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

public void test338()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrMatcher strMatcher0 = StrMatcher.spaceMatcher();
      boolean boolean0 = strBuilder0.contains(strMatcher0);
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher("");
      StrBuilder strBuilder1 = strBuilder0.deleteAll('K');
      StrBuilder strBuilder2 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder3 = strBuilder0.append(0);
      StrBuilder strBuilder4 = strBuilder3.append(strBuilder0, 0, 0);
      StrBuilder strBuilder5 = strBuilder0.deleteAll("line.separator");
      int int0 = strBuilder3.lastIndexOf('K');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3997
      strBuilder0.deleteCharAt(3997);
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
      StrBuilder strBuilder3 = strBuilder1.replaceFirst("|h lZME_}W~, >", "|h lZME_}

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

public void test576()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.minimizeCapacity();
      StrBuilder strBuilder2 = strBuilder0.reverse();
      int int0 = 0;
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("AKYmU\"c[i|bJ");
      int int1 = strBuilder1.indexOf((StrMatcher) strMatcher_StringMatcher0, 3);
      StrBuilder strBuilder3 = strBuilder1.deleteAll('d');
      String string0 = ";LU:'sYBqV";
      StrBuilder strBuilder4 = strBuilder2.replaceFirst(";LU:'sYBqV", ";LU:'sYBqV");
      int int2 = (-1531);
      int int3 = (-1251);
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: -1251
      strBuilder_StrBuilderWriter0.write(charArray0, (-1531), (-1251));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test94()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append(0.0);
      int int0 = 0;
      StrBuilder strBuilder2 = strBuilder0.ensureCapacity(0);
      StrMatcher strMatcher0 = StrMatcher.commaMatcher();
      int int1 = strBuilder1.lastIndexOf(strMatcher0, 0);
      int int2 = 117;
      StrBuilder strBuilder3 = strBuilder1.insert(0, 117);
      StrBuilder strBuilder4 = strBuilder3.deleteAll("Y[2JDcw8e[XH9\",~:");
      int int3 = 0;
      StrBuilder strBuilder5 = strBuilder1.ensureCapacity(0);
      int int4 = 0;
      char[] charArray0 = new char[3];
      charArray0[0] = '8';
      charArray0[1] = '/';
      charArray0[2] = 'A';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      strBuilder5.deleteCharAt(117);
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

public void test980()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(963);
      boolean boolean0 = strBuilder0.contains('e');
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      Object[] objectArray0 = new Object[5];
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      objectArray0[0] = object0;
      objectArray0[1] = (Object) strBuilder1;
      objectArray0[2] = (Object) strBuilder1;
      objectArray0[3] = (Object) strBuilder0;
      objectArray0[4] = (Object) strBuilder1;
      StrBuilder strBuilder3 = strBuilder0.appendWithSeparators(objectArray0, "");
      int int0 = strBuilder1.length();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators(objectArray0, "j$JY-q");
      StrBuilder strBuilder5 = strBuilder4.deleteAll("C!RRn5");
      StrBuilder strBuilder6 = strBuilder4.deleteFirst("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(3346);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1811()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StringBuffer stringBuffer1 = new StringBuffer(stringBuffer0);
      StrBuilder strBuilder1 = strBuilder0.deleteFirst((String) null);
      StrBuilder strBuilder2 = strBuilder0.setLength(963);
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("@l<,cl_/inHcuq");
      String string1 = strBuilder3.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("eUlUpTq\"JV");
      StrBuilder strBuilder4 = strBuilder3.deleteFirst("");
      StrBuilder strBuilder5 = new StrBuilder(116);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder5.substring(29);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1006()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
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
    }

public void test1245()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) "StrTokenizer[not tokenized yet]";
      objectArray0[1] = (Object) strBuilder3;
      objectArray0[2] = (Object) strBuilder3;
      objectArray0[3] = (Object) "StrTokenizer[not tokenized yet]";
      objectArray0[4] = (Object) strBuilder3;
      StrBuilder strBuilder4 = strBuilder0.appendWithSeparators(objectArray0, "");
      int int0 = strBuilder0.length();
      StrBuilder strBuilder5 = new StrBuilder("");
      StrBuilder strBuilder6 = strBuilder5.deleteFirst("^i!pXe");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.substring(4005);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1120()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "#:LP");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq");
      StrBuilder strBuilder3 = strBuilder0.setLength(13);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder0.deleteAll("Bg056J");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      StrBuilder strBuilder5 = strBuilder3.deleteFirst((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1254()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "#:LP");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("@l<,cl_/inHcuq");
      StrBuilder strBuilder2 = strBuilder0.setLength(13);
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder3 = strBuilder0.deleteAll("Bg056J");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      StrBuilder strBuilder4 = strBuilder2.deleteFirst((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.substring(39);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1810()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder((-1377));
      boolean boolean0 = strBuilder1.contains('.');
      StrBuilder strBuilder2 = strBuilder1.replaceAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "/SfF1dMcU<z}zP[Se");
      StrBuilder strBuilder3 = strBuilder2.deleteAll_original("J{");
      int int0 = strBuilder1.length();
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Object[]) null, "");
      StrBuilder strBuilder5 = strBuilder0.deleteAll("?!`");
      StrBuilder strBuilder6 = strBuilder3.deleteFirst((String) null);
      StrBuilder strBuilder7 = new StrBuilder(0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1377
      strBuilder7.substring((-1377));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test967()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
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
    }

public void test1945()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(13);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder4 = strBuilder3.setLength(3996);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder strBuilder5 = strBuilder3.deleteAll("4.1");
      StrBuilder strBuilder6 = new StrBuilder(3996);
      String string1 = strBuilder5.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("java.home");
      int int0 = (-564);
      StrBuilder strBuilder7 = new StrBuilder((-564));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder7.replace((StrMatcher) strMatcher_StringMatcher0, (String) null, 3996, 3996, (-361));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1160()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "#:LP");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq");
      StrBuilder strBuilder3 = strBuilder0.setLength(13);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder0.deleteAll("Bg056J");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) null;
      StrBuilder strBuilder5 = strBuilder3.appendWithSeparators(objectArray0, "A3tnTc*[|8!l1p3|");
      StrBuilder strBuilder6 = strBuilder2.deleteAll("A3tnTc*[|8!l1p3|");
      StrBuilder strBuilder7 = strBuilder3.deleteFirst("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.substring(92);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test681()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "#:LP");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq");
      StrBuilder strBuilder3 = strBuilder0.setLength(13);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder0.deleteAll("Bg056J");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      int int0 = 2;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace((StrMatcher) strMatcher_StringMatcher0, "", 19, 108, 2);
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

public void test250()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder strBuilder4 = new StrBuilder("Invalid offset: ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1629
      strBuilder4.insert((-1629), false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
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

public void test3_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}

public void test2007()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder4 = strBuilder2.setLength(3765);
      StrBuilder strBuilder5 = strBuilder4.deleteAll("OS/2");
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder4.deleteFirst("StrTokenizer[not tokenized yet]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2215()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      String string0 = null;
      StrBuilder strBuilder1 = strBuilder0.deleteFirst((String) null);
      int int0 = 2133;
      StrBuilder strBuilder2 = strBuilder0.setLength(2133);
      StrBuilder strBuilder3 = new StrBuilder(2133);
      StrBuilder strBuilder4 = strBuilder0.deleteAll("java.vm.vendor");
      String string1 = strBuilder3.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = null;
      strMatcher_StringMatcher0 = new StrMatcher.StringMatcher((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2075()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.vendor");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(4);
      StrBuilder strBuilder2 = strBuilder0.deleteAll(",}#a.IRb*V_[a1q}

public void test513()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("oDXCOECz!&dv");
      StrBuilder strBuilder1 = strBuilder0.append(false);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("d/n&T;dlN~bM`S");
      int int0 = (-1535);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadLeft((Object) "oDXCOECz!&dvfalse", (-1535), '-');
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("");
      int int1 = (-2022);
      String string0 = strBuilder0.midString((-1535), 18);
      StrBuilder strBuilder5 = new StrBuilder("Invalid offset: ");
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight((-3363), (-1535), 'A');
      boolean boolean0 = strBuilder5.equalsIgnoreCase(strBuilder6);
      StrBuilder strBuilder7 = strBuilder1.clear();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -921
      strBuilder4.insert((-921), true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}