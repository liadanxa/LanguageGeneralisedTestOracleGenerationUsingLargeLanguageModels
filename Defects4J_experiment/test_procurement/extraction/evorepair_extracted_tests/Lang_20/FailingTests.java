// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.StringWriter;
import java.lang.System;
import java.nio.Buffer;
import java.nio.CharBuffer;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.ListIterator;
import java.util.Locale;
import java.util.PriorityQueue;
import java.util.ServiceLoader;
import java.util.Set;
import java.util.SortedSet;
import java.util.Spliterator;
import java.util.Stack;
import java.util.TreeSet;
import java.util.Vector;
import java.util.function.Consumer;
import java.util.function.Predicate;
import java.util.stream.Stream;
import org.apache.commons.lang3.StringUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test2138()  throws Throwable  {
    try {
      String string0 = "RfV4s";
      String string1 = StringUtils.reverseDelimited("RfV4s", 'e');
      int int0 = StringUtils.indexOfDifference((CharSequence) "RfV4s", (CharSequence) "RfV4s");
      int int1 = StringUtils.indexOfAnyBut((CharSequence) "RfV4s", (CharSequence) "RfV4s");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "RfV4s";
      objectArray0[1] = (Object) "RfV4s";
      objectArray0[2] = (Object) "RfV4s";
      objectArray0[3] = (Object) "RfV4s";
      objectArray0[4] = (Object) "RfV4s";
      objectArray0[5] = (Object) "RfV4s";
      Object object0 = new Object();
      objectArray0[6] = object0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "q&uA-16|,", 65, 8192);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2144()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      String string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948);
      boolean boolean0 = StringUtils.containsNone((CharSequence) " 4e .eQ", "");
      int int0 = 0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 0, 2948);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1582()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      String string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948);
      String string1 = StringUtils.join(objectArray0, '8', 0, (-1621));
      String string2 = StringUtils.substringBeforeLast("i4<g!d4VesJ'iv", "+MWB!X#b#MgD) Im{}");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "=ot-m'@_OQUBZ6j(&", (-1621), 2948);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test973()  throws Throwable  {
    try {
      String string0 = StringUtils.reverseDelimited("RfV4s", 'e');
      int int0 = StringUtils.indexOfDifference((CharSequence) "RfV4s", (CharSequence) "RfV4s");
      int int1 = StringUtils.indexOfAnyBut((CharSequence) "RfV4s", (CharSequence) "RfV4s");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "RfV4s";
      objectArray0[1] = (Object) "RfV4s";
      objectArray0[2] = (Object) "RfV4s";
      objectArray0[3] = (Object) "RfV4s";
      objectArray0[4] = (Object) "RfV4s";
      objectArray0[5] = (Object) "RfV4s";
      Object object0 = new Object();
      objectArray0[6] = object0;
      String string1 = "q&uA-16|,";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "q&uA-16|,", 65, 8192);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1883()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[6];
      Object object0 = new Object();
      char char0 = '';
      String string0 = null;
      String string1 = StringUtils.leftPad((String) null, (-2841), '');
      char char1 = '';
      char char2 = 'L';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'L', 1, (int) '');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1837()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[6];
      Object object0 = new Object();
      String string0 = StringUtils.leftPad((String) null, (-2841), '');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'L', 1, 11);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2392()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      String string0 = "sun.text.Normalizer";
      String string1 = StringUtils.strip("sun.text.Normalizer");
      boolean boolean0 = StringUtils.endsWith("sun.text.Normalizer", "sun.text.Normalizer");
      int int0 = StringUtils.indexOfDifference((CharSequence) "sun.text.Normalizer", (CharSequence) "sun.text.Normalizer");
      Object object0 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "sun.text.Normalizer is not available", (-1), 16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1420()  throws Throwable  {
    try {
      String string0 = StringUtils.reverseDelimited("RfV4s", 'e');
      int int0 = StringUtils.indexOfDifference((CharSequence) "RfV4s", (CharSequence) "RfV4s");
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      String string1 = StringUtils.join(objectArray0, "RfV4s", (-1), (-1));
      boolean boolean0 = StringUtils.containsNone((CharSequence) " 4e .eQ", " 4e .eQ");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, " 4e .eQ", (-1), 2822);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1358()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[6];
      Object object0 = new Object();
      String string0 = null;
      String string1 = StringUtils.leftPad((String) null, (-2841), '');
      char char0 = '';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'L', 1, 11);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1161()  throws Throwable  {
    try {
      String string0 = StringUtils.strip("0|eQ6_oAh{38");
      String[] stringArray0 = StringUtils.split("");
      String string1 = StringUtils.join((Object[]) stringArray0);
      String string2 = StringUtils.center("b<iB/EHsjb<iB/EHsj", (-957), ']');
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -957, Size: 0
      linkedList0.listIterator((-957));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1081()  throws Throwable  {
    try {
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      boolean boolean0 = treeSet0.isEmpty();
      LinkedHashSet<Object> linkedHashSet0 = new LinkedHashSet<Object>(treeSet0);
      char char0 = '';
      Object[] objectArray0 = new Object[0];
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '', (-414), 90);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1013()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      String string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948);
      boolean boolean0 = StringUtils.containsNone((CharSequence) " 4e .eQ", "");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 0, 2948);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test867()  throws Throwable  {
    try {
      String string0 = StringUtils.lowerCase("");
      Object object0 = new Object();
      Object object1 = new Object();
      int int0 = 2948;
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "$u/c)]lh0n";
      objectArray0[2] = object0;
      objectArray0[3] = object0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 764, 9974);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test1081()  throws Throwable  {
    try {
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      boolean boolean0 = treeSet0.isEmpty();
      LinkedHashSet<Object> linkedHashSet0 = new LinkedHashSet<Object>(treeSet0);
      char char0 = '';
      Object[] objectArray0 = new Object[0];
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '', (-414), 90);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1013()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      String string0 = StringUtils.join(objectArray0, "p>/*<y7BEky1u", 2948, 2948);
      boolean boolean0 = StringUtils.containsNone((CharSequence) " 4e .eQ", "");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 0, 2948);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test867()  throws Throwable  {
    try {
      String string0 = StringUtils.lowerCase("");
      Object object0 = new Object();
      Object object1 = new Object();
      int int0 = 2948;
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "$u/c)]lh0n";
      objectArray0[2] = object0;
      objectArray0[3] = object0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 764, 9974);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3378()  throws Throwable  {
    try {
      String string0 = "\\s+";
      String[] stringArray0 = StringUtils.split("The Array must not be null", "~GW]DF0]y^C-%I", 10);
      String string1 = StringUtils.join((Object[]) stringArray0);
      char char0 = '.';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, '.', (-862), 1932);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3292()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      String string1 = StringUtils.overlay((String) null, (String) null, 2, (-1054));
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      String string2 = StringUtils.join(objectArray0);
      char char0 = '0';
      Object object0 = new Object();
      Object object1 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "sk5Y", (-1054), 27);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2956()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      String string1 = StringUtils.overlay((String) null, (String) null, 2, (-1054));
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      String string2 = StringUtils.join(objectArray0);
      Object object0 = new Object();
      Object object1 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "sk5Y", (-1054), 27);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2074()  throws Throwable  {
    try {
      String string0 = "";
      String[] stringArray0 = StringUtils.split("", "", 0);
      String string1 = StringUtils.join((Object[]) stringArray0);
      String string2 = " vs ";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "", 14, 234);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2705()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.split("", "", 0);
      String string0 = StringUtils.join((Object[]) stringArray0);
      String string1 = " vs ";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, 'G', 0, 234);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3278()  throws Throwable  {
    try {
      String string0 = null;
      String string1 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      String string2 = StringUtils.overlay((String) null, (String) null, 2, (-1054));
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      String string3 = StringUtils.join(objectArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '0', 2, 2241);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2298()  throws Throwable  {
    try {
      String string0 = null;
      String string1 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      String string2 = null;
      String string3 = StringUtils.overlay((String) null, (String) null, 2, (-1054));
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      String string4 = StringUtils.join(objectArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '0', 2, 2241);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1613()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      int int0 = StringUtils.indexOfAny((CharSequence) null, "");
      int int1 = StringUtils.indexOfIgnoreCase((CharSequence) null, (CharSequence) null, (-1));
      boolean boolean1 = StringUtils.containsIgnoreCase((CharSequence) null, (CharSequence) null);
      String string1 = StringUtils.uncapitalize((String) null);
      int int2 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) null);
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) null;
      Object object0 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, (String) null, 16, 24);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1369()  throws Throwable  {
    try {
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      Object object3 = new Object();
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "NFD";
      String string0 = StringUtils.join(objectArray0, "NFD");
      CharSequence[] charSequenceArray0 = new CharSequence[5];
      charSequenceArray0[0] = (CharSequence) "NFD";
      charSequenceArray0[1] = (CharSequence) "NFD";
      int int0 = StringUtils.indexOf(charSequenceArray0[1], 16, 2671);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charSequenceArray0, "NFD", (-3012), 9985);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1304()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, (-763));
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      int int0 = StringUtils.indexOfAny((CharSequence) null, "");
      boolean boolean1 = StringUtils.containsIgnoreCase((CharSequence) null, (CharSequence) null);
      String string1 = StringUtils.uncapitalize((String) null);
      int int1 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) null);
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      Object object0 = new Object();
      objectArray0[5] = object0;
      String string2 = StringUtils.join(objectArray0, (String) null);
      CharSequence[] charSequenceArray0 = new CharSequence[3];
      String string3 = StringUtils.strip("");
      charSequenceArray0[0] = (CharSequence) "";
      charSequenceArray0[1] = (CharSequence) null;
      charSequenceArray0[2] = (CharSequence) null;
      int int2 = StringUtils.indexOfAny((CharSequence) "java.lang.Object@38846306", charSequenceArray0);
      char[] charArray0 = new char[1];
      charArray0[0] = 'S';
      boolean boolean2 = StringUtils.containsOnly((CharSequence) null, charArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '&', 0, 4096);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test509()  throws Throwable  {
    try {
      String string0 = "";
      String[] stringArray0 = StringUtils.split("", "", 0);
      String string1 = StringUtils.join((Object[]) stringArray0);
      String string2 = " vs ";
      char char0 = 'G';
      char char1 = '%';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, '%', (-1623), 234);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[6];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      Object object4 = new Object();
      objectArray0[4] = object4;
      Object object5 = new Object();
      objectArray0[5] = object5;
      String string0 = "K][/pWsMn\\oFgSxco";
      int int0 = (-603);
      int int1 = 0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "K][/pWsMnoFgSxco", (-603), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      String string0 = StringUtils.reverse("J.I,)@YXU-");
      boolean boolean0 = StringUtils.isNumericSpace("-UXY@),I.J");
      String string1 = StringUtils.strip("", "defects4j.instrumentation.enabled");
      boolean boolean1 = StringUtils.isWhitespace("J.I,)@YXU-");
      boolean boolean2 = StringUtils.isBlank("");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "J.I,)@YXU-";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "J.I,)@YXU-";
      stringArray0[6] = "defects4j.instrumentation.enabled";
      stringArray0[7] = "";
      stringArray0[8] = "";
      String string2 = StringUtils.replaceEach("J.I,)@YXU-", stringArray0, stringArray0);
      String string3 = StringUtils.rightPad("", 0);
      String string4 = StringUtils.substringAfterLast("", "");
      String string5 = StringUtils.trimToEmpty("");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 9
      StringUtils.join((Object[]) stringArray0, "J.I,)@YXU-", 0, 65);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      String string0 = "org.apache.commons.lang3.CharUtils";
      String string1 = StringUtils.stripToNull("org.apache.commons.lang3.CharUtils");
      boolean boolean0 = StringUtils.isAlphanumericSpace("org.apache.commons.lang3.CharUtils");
      Object[] objectArray0 = new Object[9];
      objectArray0[0] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[1] = (Object) "org.apache.commons.lang3.CharUtils";
      Object object0 = new Object();
      objectArray0[2] = object0;
      objectArray0[3] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[4] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[5] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[6] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[7] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[8] = (Object) "org.apache.commons.lang3.CharUtils";
      int int0 = 481;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -898
      StringUtils.join(objectArray0, '0', (-898), 481);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test422()  throws Throwable  {
    try {
      String string0 = "org.apache.commons.lang3.CharUtils";
      String string1 = StringUtils.stripToNull("org.apache.commons.lang3.CharUtils");
      Object[] objectArray0 = new Object[9];
      objectArray0[0] = (Object) "org.apache.commons.lang3.CharUtils";
      Object object0 = new Object();
      objectArray0[2] = object0;
      objectArray0[3] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[4] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[5] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[6] = (Object) "org.apache.commons.lang3.CharUtils";
      objectArray0[8] = (Object) "org.apache.commons.lang3.CharUtils";
      int int0 = 481;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -898
      StringUtils.join(objectArray0, '0', (-898), 481);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      String string0 = "vL9&70,QKRn0~A";
      String string1 = StringUtils.difference("vL9&70,QKRn0~A", "vL9&70,QKRn0~A");
      boolean boolean0 = StringUtils.equalsIgnoreCase("vL9&70,QKRn0~A", "");
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "");
      int int0 = 107;
      int int1 = StringUtils.indexOf((CharSequence) "vL9&70,QKRn0~A", 107, (-1065));
      String string2 = "H2MoUP?SO";
      String string3 = StringUtils.substring("H2MoUP?SO", (-1));
      int int2 = StringUtils.indexOf((CharSequence) "vL9&70,QKRn0~A", (-1), (-1));
      boolean boolean1 = StringUtils.isNotBlank("");
      boolean boolean2 = StringUtils.containsWhitespace("vL9&70,QKRn0~A");
      int int3 = 798;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "H2MoUP?SO", 90, 798);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test705()  throws Throwable  {
    try {
      String string0 = "";
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      Object object3 = new Object();
      Object object4 = new Object();
      Object object5 = new Object();
      Object object6 = new Object();
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = object6;
      int int0 = 3213;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 2518, 3213);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test677()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultString("q^t_", "q^t_");
      String string1 = StringUtils.chop("q^t_");
      boolean boolean0 = StringUtils.endsWithIgnoreCase("q^t", "");
      char[] charArray0 = new char[6];
      charArray0[0] = 'q';
      charArray0[1] = ':';
      charArray0[2] = '@';
      charArray0[3] = ':';
      charArray0[4] = 'q';
      charArray0[5] = '1';
      boolean boolean1 = StringUtils.containsOnly((CharSequence) "", charArray0);
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) "q^t";
      objectArray0[1] = (Object) ':';
      objectArray0[2] = (Object) '1';
      objectArray0[3] = (Object) "q^t";
      Object object0 = new Object();
      objectArray0[4] = object0;
      objectArray0[5] = (Object) "q^t_";
      objectArray0[6] = (Object) "q^t_";
      objectArray0[7] = (Object) 'q';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 30
      StringUtils.join(objectArray0, '@', 30, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test542()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOfAny((CharSequence) null, "");
      String string0 = StringUtils.removeEnd("Q/-ClZd", (String) null);
      int int1 = StringUtils.lastIndexOf((CharSequence) "Q/-ClZd", 0, 1131);
      String[] stringArray0 = StringUtils.splitByWholeSeparator("Q/-ClZd", (String) null);
      int int2 = StringUtils.indexOfIgnoreCase((CharSequence) "Q/-ClZd", (CharSequence) null, (-1));
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "");
      String string1 = StringUtils.uncapitalize((String) null);
      String string2 = StringUtils.substringAfterLast((String) null, "Q/-ClZd");
      int int3 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "", 16);
      int int4 = 122;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray1, "Q/-ClZd", (-1), 122);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test529()  throws Throwable  {
    try {
      String string0 = StringUtils.difference("vL9&70,QKRn0~A", "vL9&70,QKRn0~A");
      boolean boolean0 = StringUtils.equalsIgnoreCase("vL9&70,QKRn0~A", "");
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "");
      int int0 = StringUtils.indexOf((CharSequence) "vL9&70,QKRn0~A", 107, (-1065));
      String string1 = StringUtils.substring("H2MoUP?SO", (-1));
      int int1 = StringUtils.indexOf((CharSequence) "vL9&70,QKRn0~A", (-1), (-1));
      boolean boolean1 = StringUtils.isNotBlank("");
      boolean boolean2 = StringUtils.containsWhitespace("vL9&70,QKRn0~A");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "H2MoUP?SO", (-1065), 798);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test185()  throws Throwable  {
    try {
      Locale locale0 = Locale.UK;
      String string0 = StringUtils.upperCase("", locale0);
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[8];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      locale_FilteringModeArray0[1] = locale_FilteringMode1;
      Locale.FilteringMode locale_FilteringMode2 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      locale_FilteringModeArray0[2] = locale_FilteringMode2;
      String string1 = StringUtils.center("", 92, '_');
      String[] stringArray0 = StringUtils.split("", (String) null);
      String string2 = StringUtils.stripStart("c&< /VW", "____________________________________________________________________________________________");
      int int0 = StringUtils.indexOfAny((CharSequence) "c&< /VW", (CharSequence[]) stringArray0);
      String string3 = StringUtils.substring("", 1558);
      Locale locale1 = Locale.GERMANY;
      String string4 = StringUtils.lowerCase((String) null, locale1);
      int int1 = StringUtils.indexOf((CharSequence) "c&< /VW", (CharSequence) "c&< /VW");
      String string5 = StringUtils.join_original((Object[]) stringArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -651
      StringUtils.join((Object[]) locale_FilteringModeArray0, 'X', (-651), (-445));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test733()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "", 0);
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "";
      Object object0 = new Object();
      objectArray0[1] = object0;
      String string1 = StringUtils.join(objectArray0, "Array and element cannot both be null");
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      PriorityQueue<CharBuffer> priorityQueue0 = new PriorityQueue<CharBuffer>((SortedSet<? extends CharBuffer>) treeSet0);
      String string2 = StringUtils.join((Iterable<?>) priorityQueue0, ", Length: ");
      String string3 = null;
      String string4 = StringUtils.swapCase((String) null);
      int int1 = StringUtils.indexOf((CharSequence) "Array and element cannot both be null", 5);
      Object[] objectArray1 = new Object[7];
      objectArray1[0] = (Object) priorityQueue0;
      objectArray1[1] = (Object) ", Length: ";
      objectArray1[2] = (Object) "java.text.Normalizer$Form";
      objectArray1[3] = (Object) ", Length: ";
      objectArray1[4] = (Object) "Array and element cannot both be null";
      objectArray1[5] = (Object) priorityQueue0;
      objectArray1[6] = (Object) ", Length: ";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray1, "", 5, 8192);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test616()  throws Throwable  {
    try {
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING;
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      String string0 = StringUtils.substring((String) null, Integer.MAX_VALUE);
      Locale locale0 = Locale.GERMANY;
      String string1 = StringUtils.lowerCase("O8\"y+iUE3<.j", locale0);
      int int0 = StringUtils.indexOf((CharSequence) "y1s=b<vl,0POEMp", (CharSequence) null);
      String string2 = StringUtils.join_original((Object[]) locale_FilteringModeArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join((Object[]) locale_FilteringModeArray0, 'g', (-1), 57);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOfAny((CharSequence) null, "");
      String string0 = "Q/-ClZd";
      String string1 = StringUtils.removeEnd("Q/-ClZd", (String) null);
      int int1 = StringUtils.lastIndexOf((CharSequence) "Q/-ClZd", 0, 1131);
      String[] stringArray0 = StringUtils.splitByWholeSeparator("Q/-ClZd", (String) null);
      int int2 = StringUtils.indexOfIgnoreCase((CharSequence) "Q/-ClZd", (CharSequence) null, (-1));
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "");
      String string2 = StringUtils.uncapitalize((String) null);
      String string3 = StringUtils.substringAfterLast((String) null, "Q/-ClZd");
      int int3 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "", 16);
      int int4 = 122;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray1, "Q/-ClZd", (-1), 122);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("0^o8?(U:.SU7N.xr");
      int int0 = StringUtils.lastOrdinalIndexOf("0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr", 646);
      boolean boolean0 = StringUtils.isEmpty("0^o8?(U:.SU7N.xr");
      String string1 = StringUtils.replaceOnce("0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr", "0^o8?(U:.SU7N.xr");
      String string2 = StringUtils.leftPad("", 0);
      String string3 = StringUtils.reverse("Minimum abbreviation width with offset is 7");
      CharSequence[] charSequenceArray0 = new CharSequence[8];
      charSequenceArray0[0] = (CharSequence) "0^o8?(U:.SU7N.xr";
      charSequenceArray0[1] = (CharSequence) "";
      charSequenceArray0[2] = (CharSequence) "7 si tesffo htiw htdiw noitaiverbba muminiM";
      charSequenceArray0[3] = (CharSequence) "";
      String string4 = StringUtils.removeEndIgnoreCase((String) null, "");
      charSequenceArray0[4] = (CharSequence) null;
      charSequenceArray0[5] = (CharSequence) "7 si tesffo htiw htdiw noitaiverbba muminiM";
      charSequenceArray0[6] = (CharSequence) "7 si tesffo htiw htdiw noitaiverbba muminiM";
      charSequenceArray0[7] = (CharSequence) "0^o8?(U:.SU7N.xr";
      boolean boolean1 = StringUtils.endsWithAny("0^o8?(U:.SU7N.xr", charSequenceArray0);
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -520
      StringUtils.join(objectArray0, '}', (-520), 65);
    }

public void test464()  throws Throwable  {
    try {
      String string0 = "9&H\\JssL77f";
      int int0 = 1;
      String string1 = StringUtils.right("9&HJssL77f", 1);
      int int1 = StringUtils.length("f");
      String string2 = StringUtils.uncapitalize("f");
      boolean boolean0 = StringUtils.isNotEmpty("f");
      String string3 = StringUtils.lowerCase("f");
      int int2 = StringUtils.getLevenshteinDistance((CharSequence) "f", (CharSequence) "9&HJssL77f", 1678);
      boolean boolean1 = StringUtils.containsIgnoreCase("f", "f");
      boolean boolean2 = StringUtils.contains((CharSequence) "f", 1);
      Object[] objectArray0 = new Object[2];
      Object object0 = new Object();
      objectArray0[0] = object0;
      objectArray0[1] = (Object) "9&HJssL77f";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "f", 1, 1678);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1012()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("+B9U('+14aNWMqN", 0, "+B9U('+14aNWMqN");
      String string1 = StringUtils.substring("+B9U('+14aNWMqN", 0);
      boolean boolean0 = StringUtils.isAlpha("+B9U('+14aNWMqN");
      Object[] objectArray0 = new Object[2];
      char char0 = 'Q';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -813
      StringUtils.join(objectArray0, 't', (-813), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test50()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[5];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      Object object4 = new Object();
      objectArray0[4] = object4;
      int int0 = (-1373);
      String string0 = StringUtils.join(objectArray0, 'Q', (-813), (-1373));
      char char0 = 'E';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -813
      StringUtils.join(objectArray0, 'E', (-813), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test803()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[5];
      Object object0 = new Object();
      objectArray0[0] = object0;
      objectArray0[1] = object0;
      Object object1 = new Object();
      objectArray0[2] = object1;
      Object object2 = new Object();
      objectArray0[3] = object2;
      Object object3 = new Object();
      objectArray0[4] = object3;
      int int0 = (-1373);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -813
      StringUtils.join(objectArray0, 'Q', (-813), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      String string0 = ",E,w@YkOBG";
      String string1 = StringUtils.chop(",E,w@YkOBG");
      CharSequence[] charSequenceArray0 = new CharSequence[3];
      charSequenceArray0[0] = (CharSequence) ",E,w@YkOBG";
      charSequenceArray0[1] = (CharSequence) ",E,w@YkOBG";
      charSequenceArray0[2] = (CharSequence) ",E,w@YkOBG";
      boolean boolean0 = StringUtils.endsWithAny(",E,w@YkOB", charSequenceArray0);
      String string2 = StringUtils.rightPad(",E,w@YkOBG", 0);
      boolean boolean1 = StringUtils.isNotEmpty(",E,w@YkOBG");
      String string3 = "CL#&0pE";
      String[] stringArray0 = null;
      String[] stringArray1 = new String[0];
      String string4 = StringUtils.replaceEach("CL#&0pE", (String[]) null, stringArray1);
      String string5 = StringUtils.removeEndIgnoreCase("CL#&0pE", "CL#&0pE");
      StringUtils stringUtils0 = new StringUtils();
      char[] charArray0 = new char[7];
      charArray0[0] = 'J';
      charArray0[1] = 'J';
      charArray0[2] = 's';
      charArray0[3] = '4';
      charArray0[4] = '\"';
      charArray0[5] = '\'';
      charArray0[6] = '0';
      int int0 = StringUtils.indexOfAny((CharSequence) ",E,w@YkOBG", charArray0);
      String string6 = StringUtils.upperCase("^");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charSequenceArray0, "", 0, 64);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test955()  throws Throwable  {
    try {
      String string0 = StringUtils.upperCase((String) null);
      String string1 = StringUtils.replaceOnce((String) null, (String) null, (String) null);
      boolean boolean0 = StringUtils.containsOnly((CharSequence) null, (char[]) null);
      String string2 = "";
      boolean boolean1 = StringUtils.containsNone((CharSequence) null, "defects4j.instrumentation.enabled");
      String string3 = StringUtils.strip("lC,5\"8]:d%W.F", "defects4j.instrumentation.enabled");
      String string4 = "\\u0";
      String string5 = StringUtils.trim(string4);
      Object object0 = new Object();
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) string5;
      objectArray0[2] = (Object) "lC,5\"8]:d%W.F";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 128
      StringUtils.join(objectArray0, '/', 128, 9975);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test918()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0, '*', 0, 0);
      char[] charArray0 = new char[7];
      charArray0[0] = '*';
      charArray0[1] = '*';
      charArray0[2] = '*';
      charArray0[3] = '*';
      charArray0[5] = '*';
      charArray0[6] = '*';
      boolean boolean0 = StringUtils.containsNone((CharSequence) "", charArray0);
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("");
      String string1 = StringUtils.right("", 0);
      String string2 = StringUtils.strip("7>k8E?6<)i7(m");
      String string3 = StringUtils.reverseDelimited(", Length: ", '*');
      String string4 = "o$AtOVfzAP8B-";
      String string5 = StringUtils.repeat((String) null, "o$AtOVfzAP8B-", (-3308));
      int int0 = StringUtils.length(", Length: ");
      String string6 = " is not in the range '0' - '9'";
      String[] stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens(";n=]dtEm/1cZG&", "", 55);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray1, 'm', 2458, 2610);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2525()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[4];
      Object object0 = new Object();
      objectArray0[1] = object0;
      Object object1 = new Object();
      objectArray0[2] = object1;
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[3];
      locale_CategoryArray0[1] = locale_Category0;
      Locale.Category locale_Category1 = Locale.Category.FORMAT;
      locale_CategoryArray0[2] = locale_Category1;
      String string0 = StringUtils.join(locale_CategoryArray0);
      boolean boolean0 = StringUtils.isAlphanumericSpace("DISPLAYFORMAT");
      String string1 = StringUtils.chop("MPZL4.Qk:i?+J");
      int int0 = StringUtils.lastIndexOf((CharSequence) null, (CharSequence) "DISPLAYFORMAT");
      boolean boolean1 = StringUtils.containsWhitespace("MPZL4.Qk:i?+");
      String[] stringArray0 = StringUtils.split("MPZL4.Qk:i?+", 'U');
      boolean boolean2 = StringUtils.isNotBlank("DISPLAYFORMAT");
      boolean boolean3 = StringUtils.containsOnly((CharSequence) "MPZL4.Qk:i?+J", "$");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, 'U', (-2698), 673);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2174()  throws Throwable  {
    try {
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      Iterator<CharBuffer> iterator0 = treeSet0.descendingIterator();
      String string0 = StringUtils.join(iterator0, "r4fRks$g 5");
      Object object0 = new Object();
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[3];
      locale_CategoryArray0[1] = locale_Category0;
      String string1 = StringUtils.join(locale_CategoryArray0);
      boolean boolean0 = StringUtils.containsNone((CharSequence) "", "O}D[Fn|U0");
      Class<Object> class0 = Object.class;
      ServiceLoader<Object> serviceLoader0 = ServiceLoader.load(class0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) locale_CategoryArray0, 'Q', (-2598), 1078);
    }

public void test2999()  throws Throwable  {
    try {
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      Iterator<CharBuffer> iterator0 = treeSet0.descendingIterator();
      String string0 = StringUtils.join(iterator0, "r4fRks$g 5");
      Object object0 = new Object();
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[3];
      locale_CategoryArray0[1] = locale_Category0;
      String string1 = StringUtils.join(locale_CategoryArray0);
      boolean boolean0 = StringUtils.containsNone((CharSequence) "", "O}D[Fn|U0");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) locale_CategoryArray0, 'Q', (-2598), 1078);
    }

public void test2991()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(656);
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[0];
      String string0 = StringUtils.join(locale_CategoryArray0);
      boolean boolean0 = StringUtils.isAlphanumericSpace("");
      String string1 = "\\u0";
      String string2 = StringUtils.chop("BMm(%`aC^owg");
      String string3 = StringUtils.defaultString("BMm(%`aC^owg");
      int int0 = StringUtils.lastIndexOf((CharSequence) "BMm(%`aC^owg", (CharSequence) string1);
      boolean boolean1 = StringUtils.isNotBlank("nIJ-U[Xra1");
      String string4 = StringUtils.remove("LC}nF2dDWZ,", 'W');
      String string5 = StringUtils.uncapitalize("7~)LWEP<");
      int int1 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "7~)LWEP<", (CharSequence) "BMm(%`aC^owg", 2917);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) locale_CategoryArray0, "", (-432), 32);
    }

public void test2931()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[20];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[6] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      String string0 = StringUtils.join(objectArray0, 'h');
      String[] stringArray0 = StringUtils.split("java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh", 'h');
      boolean boolean0 = StringUtils.isNotBlank("java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh");
      boolean boolean1 = StringUtils.containsOnly((CharSequence) "java.lang.Object@1a4cbb95hhjava.lang.Object@7072a153hjava.lang.Object@6794a5dehhhjava.lang.Object@6519d49fhhhhhhhhhhhhh", "java.text.Normalizer$Form");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '&', (-1138), 1498);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2503()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[4];
      Object object0 = new Object();
      objectArray0[1] = object0;
      Object object1 = new Object();
      objectArray0[2] = object1;
      Object object2 = new Object();
      String string0 = StringUtils.stripStart("x-uHXl(", "org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils");
      String[] stringArray0 = StringUtils.split("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils", 'P');
      String string1 = StringUtils.join_original(objectArray0);
      boolean boolean0 = StringUtils.isNotBlank("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils");
      String string2 = StringUtils.remove("org.apache.commons.lang3.CharSequenceUtilsorg.apache.commons.lang3.CharSequenceUtils", '`');
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "java.lang.Object@62aebbf8java.lang.Object@4d59ead1", (CharSequence) "x-uHXl(", 32);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "_03p", (-3203), 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3013()  throws Throwable  {
    try {
      String string0 = StringUtils.join((Locale.Category[]) null);
      Object object0 = new Object();
      Object object1 = new Object();
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "BMm(%`aC^owg";
      String string1 = StringUtils.join(objectArray0, 'Q');
      String string2 = "+oF\"B78<L8ySnF";
      int int0 = (-905);
      String string3 = StringUtils.rightPad("+oF\"B78<L8ySnF", (-905), "vp8;k2vfq)WmA");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "BMm(%`aC^owg", (-2004), (-331));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3295()  throws Throwable  {
    try {
      TreeSet<CharBuffer> treeSet0 = new TreeSet<CharBuffer>();
      Iterator<CharBuffer> iterator0 = treeSet0.descendingIterator();
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[2];
      Locale.Category locale_Category0 = Locale.Category.FORMAT;
      locale_CategoryArray0[0] = locale_Category0;
      Locale.Category locale_Category1 = Locale.Category.DISPLAY;
      locale_CategoryArray0[1] = locale_Category1;
      String string0 = StringUtils.join(locale_CategoryArray0);
      boolean boolean0 = StringUtils.isAlphanumericSpace("FORMATDISPLAY");
      String string1 = StringUtils.chop("FORMATDISPLAY");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) locale_CategoryArray0, 'J', 127, 2752);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1459()  throws Throwable  {
    try {
      String string0 = StringUtils.upperCase(")qOnc,N<L]Z[");
      char[] charArray0 = new char[1];
      charArray0[0] = '[';
      boolean boolean0 = StringUtils.containsAny((CharSequence) ")QONC,N<L]Z[", charArray0);
      int int0 = StringUtils.indexOfAnyBut((CharSequence) ")QONC,N<L]Z[", charArray0);
      boolean boolean1 = StringUtils.isNotEmpty(")qOnc,N<L]Z[");
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) ")QONC,N<L]Z[";
      objectArray0[1] = (Object) '[';
      objectArray0[2] = (Object) ")QONC,N<L]Z[";
      Object object0 = new Object();
      objectArray0[3] = object0;
      objectArray0[4] = (Object) ")QONC,N<L]Z[";
      objectArray0[5] = (Object) '[';
      Object object1 = new Object();
      String string1 = StringUtils.join(objectArray0, '@');
      String string2 = StringUtils.replaceChars(")QONC,N<L]Z[", "c-h9", "]");
      String string3 = StringUtils.reverse("Arguments cannot both be nullB");
      boolean boolean2 = StringUtils.isEmpty("Bllun eb htob tonnac stnemugrA");
      String string4 = StringUtils.lowerCase("]");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "Bllun eb htob tonnac stnemugrA");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'T', 0, 583);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1302()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultString("M?5lsLb73l|v|*", "Search and Replace array lengths don't match: ");
      String string1 = StringUtils.chomp(" ");
      String string2 = StringUtils.upperCase(" ");
      int int0 = StringUtils.lastIndexOf((CharSequence) " ", (CharSequence) "M?5lsLb73l|v|*");
      boolean boolean0 = StringUtils.containsWhitespace("Search and Replace array lengths don't match: ");
      String[] stringArray0 = StringUtils.split("[hDIclone", 'e');
      String string3 = StringUtils.join_original((Object[]) stringArray0);
      boolean boolean1 = StringUtils.isNotBlank("Search and Replace array lengths don't match: ");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "M?5lsLb73l|v|*", (-1), 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test265()  throws Throwable  {
    try {
      String string0 = "8t~iUF*";
      String string1 = StringUtils.strip("8t~iUF*");
      int int0 = StringUtils.indexOfAny((CharSequence) "8t~iUF*", "8t~iUF*");
      boolean boolean0 = StringUtils.containsOnly((CharSequence) "8t~iUF*", (String) null);
      String[] stringArray0 = new String[1];
      stringArray0[0] = "8t~iUF*";
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "8t~iUF*");
      String string2 = "f";
      String string3 = StringUtils.stripStart((String) null, "f");
      boolean boolean1 = StringUtils.isNotEmpty("8t~iUF*");
      int int1 = StringUtils.lastOrdinalIndexOf((CharSequence) null, (CharSequence) null, 0);
      String string4 = StringUtils.removeEnd("x-uHXl(", "8t~iUF*");
      String string5 = StringUtils.chop("x-uHXl(");
      int int2 = StringUtils.lastIndexOf((CharSequence) null, (CharSequence) "8t~iUF*");
      Object object0 = new Object();
      Object object1 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "", (-1117), 33);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1760()  throws Throwable  {
    try {
      String string0 = StringUtils.difference(";]1UF50l[", ";]1UF50l[");
      String string1 = StringUtils.reverseDelimited("", '?');
      String string2 = StringUtils.swapCase(", '");
      String string3 = StringUtils.uncapitalize("");
      String[] stringArray0 = new String[3];
      stringArray0[0] = ";]1UF50l[";
      stringArray0[1] = "...";
      stringArray0[2] = ", '";
      String string4 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0);
      int int0 = StringUtils.indexOfAny((CharSequence) "z'$77b", "");
      String string5 = StringUtils.lowerCase("");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 5
      StringUtils.join((Object[]) stringArray0, "", 5, 1736);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1589()  throws Throwable  {
    try {
      String string0 = "[z![m\"k:1>16";
      String string1 = "";
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("[z![m\"k:1>16", "");
      String string2 = StringUtils.upperCase("");
      String string3 = StringUtils.getCommonPrefix(stringArray0);
      String string4 = "...";
      String string5 = StringUtils.stripEnd("", "...");
      String string6 = "^R /\"we!Pa*b";
      String string7 = StringUtils.deleteWhitespace("");
      int int0 = (-976);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -976
      StringUtils.join((Object[]) stringArray0, ',', (-976), (-486));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test944()  throws Throwable  {
    try {
      String string0 = "MEHQe";
      String string1 = StringUtils.substring("MEHQe", (-1360), 116);
      String[] stringArray0 = new String[1];
      stringArray0[0] = "MEHQe";
      String string2 = StringUtils.getCommonPrefix(stringArray0);
      String string3 = StringUtils.stripEnd("MEHQe", "org.apache.commons.lang3.CharUtils");
      String string4 = StringUtils.lowerCase((String) null);
      int int0 = 5;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -7
      StringUtils.join((Object[]) stringArray0, ',', (-7), 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1747()  throws Throwable  {
    try {
      String string0 = StringUtils.difference(";]1UF50l[", ";]1UF50l[");
      String string1 = StringUtils.reverseDelimited("", '?');
      String string2 = StringUtils.substringAfter("", ", '");
      String string3 = StringUtils.uncapitalize("");
      String[] stringArray0 = new String[3];
      stringArray0[1] = "...";
      stringArray0[2] = ", '";
      String string4 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0);
      int int0 = StringUtils.indexOfAny((CharSequence) "z'$77b", "");
      String string5 = StringUtils.center("K~hKDIJb[(\u0002", (int) '?');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join((Object[]) stringArray0, "", (-1), 1736);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62()  throws Throwable  {
    try {
      String string0 = StringUtils.substringAfterLast(", Length: 0", " is not in the range '0' - '9'");
      int int0 = StringUtils.ordinalIndexOf("", ", Length: 0", 4324);
      String string1 = StringUtils.rightPad(", Length: 0", 4324);
      boolean boolean0 = StringUtils.isAllLowerCase(" is not in the range '0' - '9'");
      String string2 = StringUtils.chop("zfF");
      String string3 = "";
      String string4 = StringUtils.chomp("");
      String[] stringArray0 = StringUtils.split("zf", "", 0);
      String string5 = StringUtils.join((Object[]) stringArray0);
      String string6 = StringUtils.upperCase(string1);
      boolean boolean1 = StringUtils.containsWhitespace(string6);
      String string7 = StringUtils.substring("", (-1));
      String string8 = StringUtils.mid(string6, 33, 33);
      String string9 = StringUtils.replaceOnce("                                 ", "zfF", "Mh#^1M1T8%vu+>Q");
      String string10 = StringUtils.stripEnd(string6, "fO^");
      String string11 = StringUtils.replaceOnce("", string6, "5N:hj=,5j&O:{dW]^%");
      int int1 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "", 33);
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      linkedList0.removeLast();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test60()  throws Throwable  {
    try {
      String string0 = "9n\"gBF+;pWtA-<";
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("9n\"gBF+;pWtA-<", "9n\"gBF+;pWtA-<", 2935);
      StringUtils stringUtils0 = new StringUtils();
      String string1 = StringUtils.uncapitalize("9n\"gBF+;pWtA-<");
      String[] stringArray1 = new String[0];
      String string2 = StringUtils.replaceEachRepeatedly("9n\"gBF+;pWtA-<", stringArray0, stringArray1);
      int int0 = StringUtils.indexOfAny((CharSequence) "", "9n\"gBF+;pWtA-<");
      String string3 = StringUtils.center("K~hKDIJb[(\u0002", (-1));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join((Object[]) stringArray0, "vb:9ib'VK", (-1), 2935);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test14()  throws Throwable  {
    try {
      String string0 = "";
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "");
      String[] stringArray1 = StringUtils.split("", "", 50);
      String string1 = StringUtils.substringAfterLast("}kFhM^%Ot", "");
      String string2 = StringUtils.replaceOnce("", "", "");
      String string3 = StringUtils.defaultString("");
      String string4 = StringUtils.remove("", "NFD");
      String string5 = "The character ";
      String[] stringArray2 = StringUtils.splitPreserveAllTokens("The character ", (String) null, 50);
      String string6 = StringUtils.lowerCase("X'&ZTv%q0r7G|g");
      int int0 = 0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 0
      StringUtils.join((Object[]) stringArray1, '|', 0, 50);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60_dup1()  throws Throwable  {
    try {
      String string0 = "9n\"gBF+;pWtA-<";
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("9n\"gBF+;pWtA-<", "9n\"gBF+;pWtA-<", 2935);
      StringUtils stringUtils0 = new StringUtils();
      String string1 = StringUtils.uncapitalize("9n\"gBF+;pWtA-<");
      String[] stringArray1 = new String[0];
      String string2 = StringUtils.replaceEachRepeatedly("9n\"gBF+;pWtA-<", stringArray0, stringArray1);
      int int0 = StringUtils.indexOfAny((CharSequence) "", "9n\"gBF+;pWtA-<");
      String string3 = StringUtils.center("K~hKDIJb[(\u0002", (-1));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join((Object[]) stringArray0, "vb:9ib'VK", (-1), 2935);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      String string0 = "";
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "");
      String[] stringArray1 = StringUtils.split("", "", 50);
      String string1 = StringUtils.substringAfterLast("}kFhM^%Ot", "");
      String string2 = StringUtils.replaceOnce("", "", "");
      String string3 = StringUtils.defaultString("");
      String string4 = StringUtils.remove("", "NFD");
      String string5 = "The character ";
      String[] stringArray2 = StringUtils.splitPreserveAllTokens("The character ", (String) null, 50);
      String string6 = StringUtils.lowerCase("X'&ZTv%q0r7G|g");
      int int0 = 0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 0
      StringUtils.join((Object[]) stringArray1, '|', 0, 50);
    }

public void test2802()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String string1 = StringUtils.remove((String) null, "");
      CharBuffer charBuffer0 = CharBuffer.allocate(126);
      CharBuffer charBuffer1 = charBuffer0.duplicate();
      String string2 = "Strings must not be null";
      String string3 = StringUtils.chomp("Strings must not be null", "");
      Locale locale0 = Locale.ITALY;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '|', 65, 123);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2793()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'o';
      charArray0[1] = 'M';
      charArray0[2] = 'H';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      boolean boolean0 = StringUtils.isNumeric(charBuffer0);
      CharBuffer[] charBufferArray0 = new CharBuffer[5];
      CharBuffer charBuffer1 = CharBuffer.allocate(2);
      charBufferArray0[0] = charBuffer0;
      charBufferArray0[1] = charBuffer0;
      charBufferArray0[2] = charBuffer0;
      char[] charArray1 = new char[6];
      charArray1[0] = 'o';
      charArray1[1] = 'M';
      charArray1[2] = 'o';
      charArray1[3] = 'M';
      charArray1[4] = 'H';
      charArray1[5] = 'H';
      CharBuffer charBuffer2 = CharBuffer.wrap(charArray1);
      charBufferArray0[3] = charBuffer2;
      CharBuffer charBuffer3 = charBuffer2.get(charArray0);
      charBufferArray0[4] = charBuffer0;
      String string0 = StringUtils.join(charBufferArray0);
      String string1 = StringUtils.removeEndIgnoreCase("oMooMooMoMHHoMo", "oMooMooMoMHHoMo");
      CharBuffer charBuffer4 = charBuffer2.duplicate();
      CharBuffer charBuffer5 = charBuffer2.put('o');
      String string2 = StringUtils.chomp("", "");
      Locale locale0 = Locale.ITALY;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charBufferArray0, '|', 1631, 8192);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1966()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'o';
      charArray0[1] = 'M';
      charArray0[2] = 'H';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      boolean boolean0 = StringUtils.isNumeric(charBuffer0);
      CharBuffer[] charBufferArray0 = new CharBuffer[5];
      charBufferArray0[0] = charBuffer0;
      charBufferArray0[1] = charBuffer0;
      charBufferArray0[2] = charBuffer0;
      char[] charArray1 = new char[6];
      charArray1[0] = 'o';
      charArray1[1] = 'M';
      charArray1[2] = 'o';
      charArray1[3] = 'M';
      charArray1[4] = 'H';
      charArray1[5] = 'H';
      CharBuffer charBuffer1 = CharBuffer.wrap(charArray1);
      charBufferArray0[3] = charBuffer1;
      CharBuffer charBuffer2 = charBuffer1.get(charArray0);
      charBufferArray0[4] = charBuffer0;
      String string0 = StringUtils.join(charBufferArray0);
      String string1 = StringUtils.removeEndIgnoreCase("oMooMooMoMHHoMo", "oMooMooMoMHHoMo");
      CharBuffer charBuffer3 = charBuffer1.duplicate();
      CharBuffer charBuffer4 = charBuffer1.put('o');
      String string2 = StringUtils.chomp("", "");
      Locale locale0 = Locale.ITALY;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charBufferArray0, '|', 1631, 8192);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2571()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(1446);
      String string0 = "E>*~xJ&c";
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) charBuffer0;
      objectArray0[3] = (Object) "E>*~xJ&c";
      CharBuffer charBuffer1 = charBuffer0.put("ii+");
      char[] charArray0 = new char[3];
      charArray0[0] = 'q';
      charArray0[1] = 'W';
      charArray0[2] = '[';
      CharBuffer charBuffer2 = charBuffer1.get(charArray0);
      CharBuffer[] charBufferArray0 = new CharBuffer[1];
      charBufferArray0[0] = charBuffer1;
      String string1 = StringUtils.join(charBufferArray0);
      String string2 = "\\u0";
      String string3 = StringUtils.removeEndIgnoreCase(string2, "r&Vl?E*Pki=");
      CharBuffer charBuffer3 = charBuffer0.duplicate();
      String string4 = StringUtils.chomp((String) null, (String) null);
      Locale locale0 = Locale.ITALY;
      String string5 = StringUtils.lowerCase((String) null, locale0);
      boolean boolean0 = StringUtils.isNotBlank((CharSequence) null);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charBufferArray0, "Y1)", (-2053), (-1303));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2761()  throws Throwable  {
    try {
      String string0 = StringUtils.swapCase("[Defects4J_BugReport_Violation]");
      int int0 = StringUtils.indexOf((CharSequence) "[dEFECTS4j_bUGrEPORT_vIOLATION]", 1040);
      Object[] objectArray0 = new Object[2];
      objectArray0[1] = (Object) "[Defects4J_BugReport_Violation]";
      objectArray0[1] = (Object) "[Defects4J_BugReport_Violation]";
      String string1 = StringUtils.join(objectArray0, ';', 1296, 1040);
      int int1 = StringUtils.lastIndexOf((CharSequence) "[Defects4J_BugReport_Violation]", (CharSequence) "[dEFECTS4j_bUGrEPORT_vIOLATION]");
      String[] stringArray0 = StringUtils.splitByWholeSeparator(", 'cuc", "ESkt_4^Oa", (-2568));
      boolean boolean0 = StringUtils.isAlphaSpace("ESkt_4^Oa");
      String[] stringArray1 = StringUtils.splitPreserveAllTokens("", ';');
      String[] stringArray2 = new String[1];
      stringArray2[0] = ", '";
      String[] stringArray3 = StringUtils.stripAll(stringArray2, "[dEFECTS4j_bUGrEPORT_vIOLATION]");
      String string2 = StringUtils.join((Object[]) stringArray1);
      String string3 = StringUtils.chomp(", '", "[dEFECTS4j_bUGrEPORT_vIOLATION]");
      Locale locale0 = Locale.ITALY;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, ';', 1, 347);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2853()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(1446);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) charBuffer0;
      objectArray0[3] = (Object) "";
      CharBuffer charBuffer1 = charBuffer0.put("ii+");
      String string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149));
      CharBuffer charBuffer2 = charBuffer1.put("p#X#41R3)Z85");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "TimeToLive of ", 1, 242);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1888()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'o';
      charArray0[1] = 'M';
      charArray0[2] = 'H';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      boolean boolean0 = StringUtils.isNumeric(charBuffer0);
      CharBuffer charBuffer1 = CharBuffer.wrap(charArray0);
      CharBuffer charBuffer2 = charBuffer1.get(charArray0);
      CharBuffer[] charBufferArray0 = new CharBuffer[4];
      charBufferArray0[0] = charBuffer2;
      charBufferArray0[1] = charBuffer2;
      charBufferArray0[2] = charBuffer0;
      charBufferArray0[3] = charBuffer0;
      String string0 = StringUtils.join(charBufferArray0);
      String string1 = "\\u0";
      String string2 = StringUtils.removeEndIgnoreCase(string1, "znBIr5>D<QgZ0");
      CharBuffer charBuffer3 = charBuffer0.duplicate();
      String string3 = StringUtils.chomp("oMHoMH", string1);
      Locale locale0 = Locale.ITALY;
      String string4 = StringUtils.lowerCase("}RZ1G:]N''", locale0);
      boolean boolean1 = StringUtils.isNotBlank(charBuffer0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) charBufferArray0, (String) null, (-3306), (-2053));
    }

public void test1276()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(1446);
      String string0 = "...";
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) charBuffer0;
      objectArray0[3] = (Object) "";
      CharBuffer charBuffer1 = charBuffer0.put("ii+");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, 1446);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test516()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(1446);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) charBuffer0;
      objectArray0[3] = (Object) "";
      CharBuffer charBuffer1 = charBuffer0.put("ii+");
      String string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149));
      String[] stringArray0 = new String[8];
      stringArray0[0] = "rZ;lu\"n/r";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "IllegalAccessException occurred";
      stringArray0[6] = "...";
      stringArray0[7] = "";
      String string1 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.ArrayUtils", stringArray0, stringArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, 'u', 2, 256);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2445()  throws Throwable  {
    try {
      CharBuffer charBuffer0 = CharBuffer.allocate(1466);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) charBuffer0;
      CharBuffer charBuffer1 = charBuffer0.put("ii+");
      String string0 = StringUtils.join(objectArray0, "p#X#41R3)Z85", 90, (-4149));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '\'', (-4149), 1466);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1017()  throws Throwable  {
    try {
      String string0 = StringUtils.stripAccents("C/U30VH");
      String[] stringArray0 = StringUtils.split("", "Wsx", 1011);
      char char0 = 'K';
      String[] stringArray1 = StringUtils.split("C/U30VH", 'K');
      boolean boolean0 = StringUtils.startsWith("C/U30VH", "");
      String[] stringArray2 = StringUtils.splitByWholeSeparator("sun.text.Normalizer", ";I';k/~yEJp", 1011);
      String string1 = "(nyZHGsc%\"Knzh";
      String string2 = StringUtils.replaceOnce("Wsx", "(nyZHGsc%\"Knzh", "");
      boolean boolean1 = StringUtils.equals((CharSequence) "C/U30VH", (CharSequence) "Wsx");
      String string3 = "";
      String string4 = StringUtils.uncapitalize("");
      String string5 = StringUtils.substring("Wsx", 2271, 2271);
      String string6 = StringUtils.right("C/U30VH", 2271);
      String string7 = StringUtils.capitalize("");
      boolean boolean2 = StringUtils.endsWith("", "");
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[1];
      String string8 = StringUtils.join(locale_CategoryArray0);
      int int0 = StringUtils.indexOf((CharSequence) "", (CharSequence) "Wsx", 2271);
      String[] stringArray3 = StringUtils.split((String) null);
      String string9 = StringUtils.abbreviateMiddle("mR_2V|D#", "mR_2V|D#", 1011);
      String[] stringArray4 = StringUtils.splitPreserveAllTokens("sun.text.Normalizer");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) locale_CategoryArray0, "Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", (-623), (-477));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test935()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[1];
      String string0 = StringUtils.chomp(" is not in the range '0' - '9'", "[jRqr*:h`DHl");
      String string1 = StringUtils.lowerCase(" is not in the range '0' - '9'");
      boolean boolean0 = StringUtils.equalsIgnoreCase(" is not in the range '0' - '9'", " is not in the range '0' - '9'");
      boolean boolean1 = StringUtils.isWhitespace(" is not in the range '0' - '9'");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) " is not in the range '0' - '9'", (CharSequence) " is not in the range '0' - '9'", 3);
      boolean boolean2 = StringUtils.isEmpty(" is not in the range '0' - '9'");
      int int1 = StringUtils.indexOfDifference((CharSequence) " is not in the range '0' - '9'", (CharSequence) " is not in the range '0' - '9'");
      String string2 = StringUtils.left("PEr", (-2453));
      String string3 = StringUtils.reverseDelimited("The character must not be nullThe character must not be null", '\u001B');
      String string4 = StringUtils.substring("IllegalArgumentException occurred", (-1), 3);
      boolean boolean3 = StringUtils.isBlank("The character must not be nullThe character must not be null");
      String string5 = "/4R4J";
      String string6 = StringUtils.reverseDelimited("NSw7k1", 'j');
      String string7 = StringUtils.reverseDelimited("The character must not be nullThe character must not be null", 'J');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join((Object[]) charSequenceArray0, 'j', (-1), 1098);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test896()  throws Throwable  {
    try {
      int int0 = (-1522);
      String string0 = StringUtils.replace("TimeToLive of ", "TimeToLive of ", "TimeToLive of ");
      String string1 = StringUtils.removeStartIgnoreCase("TimeToLive of ", "TimeToLive of ");
      String string2 = StringUtils.uncapitalize("The Character $ust not be null");
      int int1 = StringUtils.INDEX_NOT_FOUND;
      String string3 = "";
      String string4 = StringUtils.removeEnd("", "");
      Object[] objectArray0 = new Object[15];
      objectArray0[0] = (Object) "TimeToLive of ";
      objectArray0[2] = (Object) ",S=|cRoX{MJ`,/ /";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "the Character $ust not be null";
      objectArray0[5] = (Object) ",S=|cRoX{MJ`,/ /";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1
      StringUtils.join(objectArray0, ';', (-1), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2146()  throws Throwable  {
    try {
      char[] charArray0 = new char[6];
      charArray0[0] = 'e';
      charArray0[1] = 'R';
      charArray0[2] = '?';
      Object[] objectArray0 = new Object[8];
      Object object0 = new Object();
      objectArray0[1] = object0;
      objectArray0[6] = (Object) 'R';
      objectArray0[7] = (Object) '?';
      String string0 = StringUtils.join(objectArray0, 'k');
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      int int0 = 16;
      Object object1 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 16
      StringUtils.join(objectArray0, '`', 16, 754);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2141()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      String string0 = StringUtils.join((Object[]) locale_FilteringModeArray0, '*');
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      Object object0 = new Object();
      int int0 = 1577;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 16
      StringUtils.join((Object[]) locale_FilteringModeArray0, '(', 16, 1577);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1770()  throws Throwable  {
    try {
      String string0 = StringUtils.overlay("org.apache.commons.lang3.StringUtils", "org.apache.commons.lang3.StringUtils", 3154, 3154);
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      String string1 = StringUtils.leftPad("org.apache.commons.lang3.StringUtils", 3154);
      String string2 = "(@}q.l";
      String string3 = StringUtils.leftPad("(@}q.l", 3154, "");
      boolean boolean0 = StringUtils.containsIgnoreCase("", "SKZ|");
      String string4 = StringUtils.stripAccents("org.apache.commons.lang3.StringUtilsorg.apache.commons.lang3.StringUtils");
      boolean boolean1 = StringUtils.isNumericSpace("");
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("SKZ|", string1, 3154);
      String string5 = StringUtils.stripEnd((String) null, (String) null);
      String string6 = StringUtils.EMPTY;
      boolean boolean2 = StringUtils.endsWith("", "SKZ|");
      boolean boolean3 = StringUtils.isNumericSpace(string3);
      String string7 = StringUtils.reverseDelimited("[Defects4J_BugReport_Violation]", 'E');
      String string8 = "\\u0";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 16
      StringUtils.join((Object[]) stringArray0, string8, 16, 305);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2146()  throws Throwable  {
    try {
      char[] charArray0 = new char[6];
      charArray0[0] = 'e';
      charArray0[1] = 'R';
      charArray0[2] = '?';
      Object[] objectArray0 = new Object[8];
      Object object0 = new Object();
      objectArray0[1] = object0;
      objectArray0[6] = (Object) 'R';
      objectArray0[7] = (Object) '?';
      String string0 = StringUtils.join(objectArray0, 'k');
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      int int0 = 16;
      Object object1 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 16
      StringUtils.join(objectArray0, '`', 16, 754);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2141()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      String string0 = StringUtils.join((Object[]) locale_FilteringModeArray0, '*');
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      Object object0 = new Object();
      int int0 = 1577;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 16
      StringUtils.join((Object[]) locale_FilteringModeArray0, '(', 16, 1577);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1601()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) "Threshold must not be negative";
      objectArray0[1] = (Object) "Threshold must not be negative";
      objectArray0[2] = (Object) 'v';
      objectArray0[3] = (Object) "Threshold must not be negative";
      Object object0 = new Object();
      objectArray0[4] = object0;
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.MAP_EXTENDED_RANGES;
      locale_FilteringModeArray0[1] = locale_FilteringMode1;
      String string0 = StringUtils.join(locale_FilteringModeArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -1783
      StringUtils.join(objectArray0, '', (-1783), (-952));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1335()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) "Threshold must not be negative";
      objectArray0[1] = (Object) "Threshold must not be negative";
      objectArray0[2] = (Object) 'v';
      objectArray0[3] = (Object) "Threshold must not be negative";
      Object object0 = new Object();
      objectArray0[4] = object0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -2
      StringUtils.join(objectArray0, "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (-2), 7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1337()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      String string0 = "Threshold must not be negative";
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) "Threshold must not be negative";
      objectArray0[1] = (Object) "Threshold must not be negative";
      objectArray0[2] = (Object) 'v';
      objectArray0[3] = (Object) "Threshold must not be negative";
      objectArray0[4] = objectArray0[1];
      int int0 = (-187);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -187
      StringUtils.join(objectArray0, "Threshold must not be negative", (-187), 128);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test571()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      char char0 = 'v';
      charArray0[0] = 'v';
      String string0 = "Threshold must not be negative";
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) "Threshold must not be negative";
      objectArray0[1] = (Object) "Threshold must not be negative";
      objectArray0[2] = (Object) 'v';
      objectArray0[3] = (Object) "Threshold must not be negative";
      Object object0 = new Object();
      objectArray0[4] = object0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -187
      StringUtils.join(objectArray0, "Threshold must not be negative", (-187), 128);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test907()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'v';
      CharBuffer[] charBufferArray0 = new CharBuffer[7];
      String string0 = StringUtils.removeEnd("", "");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 7
      StringUtils.join((Object[]) charBufferArray0, 'v', 0, 9977);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1198()  throws Throwable  {
    try {
      String string0 = "<?jkj z1";
      String string1 = "sun.text.Normalizer";
      String string2 = StringUtils.difference("<?jkj z1", "sun.text.Normalizer");
      int int0 = StringUtils.indexOf((CharSequence) "sun.text.Normalizer", 2277, 2277);
      Locale locale0 = Locale.ITALIAN;
      boolean boolean0 = locale0.hasExtensions();
      boolean boolean1 = locale0.hasExtensions();
      String string3 = StringUtils.upperCase(" is less than 0: ", locale0);
      String string4 = StringUtils.remove("HBM:wPs", "6%h,");
      Object object0 = new Object();
      Object[] objectArray0 = new Object[9];
      Object object1 = new Object();
      objectArray0[0] = object1;
      Locale locale1 = Locale.forLanguageTag("normalize");
      objectArray0[1] = (Object) "sun.text.Normalizer";
      objectArray0[2] = (Object) locale0;
      objectArray0[3] = (Object) "<?jkj z1";
      objectArray0[4] = (Object) "sun.text.Normalizer";
      objectArray0[5] = (Object) "sun.text.Normalizer";
      objectArray0[6] = (Object) locale0;
      objectArray0[7] = (Object) "sun.text.Normalizer";
      objectArray0[8] = (Object) "6%h,";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -2437
      StringUtils.join(objectArray0, 'r', (-2437), 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1071()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("java.text.Normalizer", "");
      int int0 = StringUtils.length("java.text.Normalizer");
      String string1 = StringUtils.remove("java.text.Normalizer", 'O');
      boolean boolean0 = StringUtils.endsWithIgnoreCase("java.text.Normalizer", "java.text.Normalizer");
      String string2 = "R'OyThJs]]:k*B";
      String string3 = StringUtils.substringAfterLast("q@kIl<", "R'OyThJs]]:k*B");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "q@kIl<";
      objectArray0[2] = (Object) "java.text.Normalizer";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "R'OyThJs]]:k*B";
      objectArray0[5] = (Object) "R'OyThJs]]:k*B";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 122
      StringUtils.join(objectArray0, '>', 122, 3572);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test972()  throws Throwable  {
    try {
      String string0 = "sun.text.Normalizer";
      String string1 = StringUtils.difference("<?jkj z1", "sun.text.Normalizer");
      int int0 = StringUtils.indexOf((CharSequence) "sun.text.Normalizer", 2277, 2277);
      Locale locale0 = Locale.ITALIAN;
      boolean boolean0 = locale0.hasExtensions();
      boolean boolean1 = locale0.hasExtensions();
      String string2 = StringUtils.upperCase(" is less than 0: ", locale0);
      String string3 = StringUtils.remove("HBM:wPs", "6%h,");
      Object object0 = new Object();
      Object[] objectArray0 = new Object[9];
      Object object1 = new Object();
      objectArray0[0] = object1;
      Locale locale1 = Locale.forLanguageTag("normalize");
      objectArray0[1] = (Object) "sun.text.Normalizer";
      objectArray0[2] = (Object) locale0;
      objectArray0[3] = (Object) "<?jkj z1";
      objectArray0[4] = (Object) "sun.text.Normalizer";
      objectArray0[5] = (Object) "sun.text.Normalizer";
      objectArray0[6] = (Object) locale0;
      objectArray0[7] = (Object) "sun.text.Normalizer";
      objectArray0[8] = (Object) "6%h,";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -2437
      StringUtils.join(objectArray0, 'r', (-2437), 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test321()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringUtils.chomp("java.text.Normalizer", "");
      int int0 = StringUtils.length("java.text.Normalizer");
      String string2 = StringUtils.remove("java.text.Normalizer", 'O');
      boolean boolean0 = StringUtils.endsWithIgnoreCase("java.text.Normalizer", "java.text.Normalizer");
      String string3 = StringUtils.substringAfterLast("q@kIl<", "R'OyThJs]]:k*B");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "q@kIl<";
      objectArray0[2] = (Object) "java.text.Normalizer";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "R'OyThJs]]:k*B";
      objectArray0[5] = (Object) "R'OyThJs]]:k*B";
      objectArray0[6] = (Object) "R'OyThJs]]:k*B";
      String string4 = "!%VWE";
      int int1 = 2745;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "!%VWE", 1, 2745);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test865()  throws Throwable  {
    try {
      String string0 = "~k|`-nLoJ|JMI";
      int int0 = 70;
      String string1 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3);
      boolean boolean0 = StringUtils.containsWhitespace("");
      Object object0 = new Object();
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) " ";
      objectArray0[1] = (Object) "~k|`-nLoJ|JMI";
      objectArray0[2] = object0;
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "";
      objectArray0[5] = (Object) "~k|`-nLoJ|JMI";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 3, 4096);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1232()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[5];
      String string0 = "U`K1`uhAu.Re";
      String string1 = StringUtils.rightPad("U`K1`uhAu.Re", 0, "U`K1`uhAu.Re");
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("SecurityException occurred", 'i');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -2437
      StringUtils.join((Object[]) stringArray0, '%', (-2437), 418);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1285()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[5];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Locale locale0 = Locale.ITALIAN;
      boolean boolean0 = locale0.hasExtensions();
      boolean boolean1 = locale0.hasExtensions();
      String string0 = StringUtils.upperCase(" is less than 0: ", locale0);
      String string1 = StringUtils.remove("EhY\"+$'*wu3>=~h)GB$", "HBM:wPs");
      Object object1 = new Object();
      Object object2 = new Object();
      Locale locale1 = Locale.forLanguageTag("EhY\"+$'*wu3>=~h)GB$");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 5
      StringUtils.join(objectArray0, '7', 3, 842);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test439()  throws Throwable  {
    try {
      String string0 = "N^th!O&jmb2`a9b";
      String string1 = StringUtils.substring("N^th!O&jmb2`a9b", 0);
      int int0 = StringUtils.indexOf((CharSequence) "N^th!O&jmb2`a9b", 256, 208);
      int int1 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "N^th!O&jmb2`a9b", (CharSequence) "N^th!O&jmb2`a9b", (-1));
      Object object0 = new Object();
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) "N^th!O&jmb2`a9b";
      objectArray0[1] = object0;
      objectArray0[2] = object0;
      Object object1 = new Object();
      objectArray0[3] = object1;
      Object object2 = new Object();
      objectArray0[4] = object2;
      objectArray0[5] = (Object) "N^th!O&jmb2`a9b";
      objectArray0[6] = (Object) "N^th!O&jmb2`a9b";
      objectArray0[7] = (Object) "N^th!O&jmb2`a9b";
      String string2 = null;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, (String) null, 32, 208);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[5];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      Object object4 = new Object();
      objectArray0[4] = object4;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // -2437
      StringUtils.join(objectArray0, 'r', (-2437), 418);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      int int0 = 3;
      String string0 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3);
      boolean boolean0 = StringUtils.containsWhitespace("");
      int int1 = StringUtils.length("");
      boolean boolean1 = StringUtils.endsWithIgnoreCase("", "~k|`-nLoJ|JMI");
      String string1 = "";
      String string2 = StringUtils.substringAfterLast("~k|`-nLoJ|JMI", "");
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "~k|`-nLoJ|JMI";
      objectArray0[2] = (Object) "~k|`-nLoJ|JMI";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "";
      objectArray0[5] = (Object) "";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, "", 0, 13);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1976()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      String string0 = StringUtils.join((Iterator<?>) null, "java.text.Normalizer is not available");
      String string1 = StringUtils.substringBetween("java.text.Normalizer is not available", (String) null);
      String string2 = "normal\"ize";
      String string3 = StringUtils.substringBeforeLast("The Character must not be null", "@oOQA0'(?OKLN0\"9to");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '`', 1, 1117);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1299()  throws Throwable  {
    try {
      ArrayDeque<CharBuffer> arrayDeque0 = new ArrayDeque<CharBuffer>();
      Iterator<CharBuffer> iterator0 = arrayDeque0.descendingIterator();
      char char0 = '[';
      String string0 = StringUtils.join(iterator0, '[');
      String string1 = StringUtils.replaceChars("The character must not be null", "Array and element cannot both be null", "~TmS");
      int int0 = StringUtils.indexOf((CharSequence) "", (CharSequence) "~TmS", (-471));
      String string2 = StringUtils.stripToNull("~TmS");
      String string3 = StringUtils.normalizeSpace("");
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "~TmS";
      String string4 = StringUtils.join(objectArray0, "'yO");
      String string5 = StringUtils.stripToNull((String) null);
      Locale locale0 = Locale.CANADA_FRENCH;
      boolean boolean0 = locale0.hasExtensions();
      Stack<Locale.LanguageRange> stack0 = new Stack<Locale.LanguageRange>();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      Object object0 = new Object();
      boolean boolean1 = stack0.remove(object0);
      TreeSet<Locale> treeSet0 = new TreeSet<Locale>();
      char char1 = 'V';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'V', (-4813), (-471));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2642()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("zLb%(q!@5 3f\u0001mpA1;", "zLb%(q!@5 3f\u0001mpA1;");
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "zLb%(q!@5 3f\u0001mpA1;", (CharSequence) "zLb%(q!@5 3f\u0001mpA1;", 32);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "";
      objectArray0[3] = (Object) "";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '{', 2466, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2341()  throws Throwable  {
    try {
      String string0 = StringUtils.substringBeforeLast("=<bU>MJ^~d0]f", "");
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "=<bU>MJ^~d0]f";
      objectArray0[3] = (Object) "=<bU>MJ^~d0]f";
      objectArray0[4] = (Object) "=<bU>MJ^~d0]f";
      Object object0 = new Object();
      objectArray0[5] = object0;
      objectArray0[6] = (Object) "";
      objectArray0[7] = (Object) "=<bU>MJ^~d0]f";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, ';', 4, 16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2157()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, 1117);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '{', 1117, (-2221));
      String string1 = StringUtils.join((Iterator<?>) null, "java.text.Normalizer is not available");
      String string2 = StringUtils.join(objectArray0);
      String string3 = StringUtils.replace("", "defects4j.instrumentation.enabled", "", 1117);
      String string4 = "normal\"ize";
      String string5 = "The Character must not be null";
      String string6 = StringUtils.substringBeforeLast("The Character must not be null", "@oOQA0'(?OKLN0\"9to");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '`', 1, 1117);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2431()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int0 = StringUtils.length("p5t.346AB=_bT(cAj]9");
      int int1 = StringUtils.indexOf((CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      String string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j');
      boolean boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array");
      String string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "");
      String string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"");
      String string4 = StringUtils.join((Object[]) stringArray0);
      String string5 = StringUtils.chomp("UAr \"g>}H");
      int int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2);
      String string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array");
      String string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1972()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, (-774));
      int int1 = (-2221);
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '{', (-774), 1059);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2137()  throws Throwable  {
    try {
      CharSequence charSequence0 = null;
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, 1117);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      String string0 = StringUtils.join((Iterator<?>) null, "java.text.Normalizer is not available");
      String string1 = StringUtils.join(objectArray0);
      String string2 = "\\u";
      String string3 = StringUtils.removeEndIgnoreCase(string2, (String) null);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'x', (-1), 892);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2208()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "zLb%(q!@5 3f\u0001mpA1;", (CharSequence) "zLb%(q!@5 3f\u0001mpA1;", 1117);
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[1] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[2] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[3] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[4] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[5] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      String string0 = StringUtils.join((Iterator<?>) null, "zLb%(q!@5 3f\u0001mpA1;");
      String string1 = StringUtils.join(objectArray0);
      String string2 = StringUtils.replace("zLb%(q!@5 3f\u0001mpA1;", (String) null, "zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;", (-2221));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'H', (-2221), 892);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2188()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int0 = StringUtils.length("p5t.346AB=_bT(cAj]9");
      int int1 = StringUtils.indexOf((CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      String string1 = "', is neither of type Map.Entry nor an Array";
      String string2 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j');
      boolean boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array");
      String string3 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "");
      String string4 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"");
      String string5 = StringUtils.join((Object[]) stringArray0);
      String string6 = StringUtils.chomp("UAr \"g>}H");
      int int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2);
      String string7 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array");
      String string8 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1211()  throws Throwable  {
    try {
      String string0 = StringUtils.replace((String) null, (String) null, (String) null);
      String string1 = StringUtils.substringAfterLast((String) null, "");
      String string2 = StringUtils.defaultString("zIV!$eX$11r", "DUia]gW$}h&");
      int int0 = StringUtils.indexOfAny((CharSequence) "zIV!$eX$11r", (String) null);
      Object[] objectArray0 = new Object[4];
      objectArray0[1] = (Object) "zIV!$eX$11r";
      objectArray0[1] = (Object) "zIV!$eX$11r";
      objectArray0[2] = (Object) "DUia]gW$}h&";
      objectArray0[3] = (Object) "zIV!$eX$11r";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, (String) null, (-1), 0);
    }

public void test2341()  throws Throwable  {
    try {
      String string0 = StringUtils.substringBeforeLast("=<bU>MJ^~d0]f", "");
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "=<bU>MJ^~d0]f";
      objectArray0[3] = (Object) "=<bU>MJ^~d0]f";
      objectArray0[4] = (Object) "=<bU>MJ^~d0]f";
      Object object0 = new Object();
      objectArray0[5] = object0;
      objectArray0[6] = (Object) "";
      objectArray0[7] = (Object) "=<bU>MJ^~d0]f";
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, ';', 4, 16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2157()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, 1117);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '{', 1117, (-2221));
      String string1 = StringUtils.join((Iterator<?>) null, "java.text.Normalizer is not available");
      String string2 = StringUtils.join(objectArray0);
      String string3 = StringUtils.replace("", "defects4j.instrumentation.enabled", "", 1117);
      String string4 = "normal\"ize";
      String string5 = "The Character must not be null";
      String string6 = StringUtils.substringBeforeLast("The Character must not be null", "@oOQA0'(?OKLN0\"9to");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '`', 1, 1117);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2431()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int0 = StringUtils.length("p5t.346AB=_bT(cAj]9");
      int int1 = StringUtils.indexOf((CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      String string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j');
      boolean boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array");
      String string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "");
      String string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"");
      String string4 = StringUtils.join((Object[]) stringArray0);
      String string5 = StringUtils.chomp("UAr \"g>}H");
      int int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2);
      String string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array");
      String string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2431()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int0 = StringUtils.length("p5t.346AB=_bT(cAj]9");
      int int1 = StringUtils.indexOf((CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      String string1 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j');
      boolean boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array");
      String string2 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "");
      String string3 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"");
      String string4 = StringUtils.join((Object[]) stringArray0);
      String string5 = StringUtils.chomp("UAr \"g>}H");
      int int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2);
      String string6 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array");
      String string7 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19);
    }

public void test1972()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, (-774));
      int int1 = (-2221);
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, '{', (-774), 1059);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2137()  throws Throwable  {
    try {
      CharSequence charSequence0 = null;
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) null, (CharSequence) null, 1117);
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      String string0 = StringUtils.join((Iterator<?>) null, "java.text.Normalizer is not available");
      String string1 = StringUtils.join(objectArray0);
      String string2 = "\\u";
      String string3 = StringUtils.removeEndIgnoreCase(string2, (String) null);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'x', (-1), 892);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2208()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "zLb%(q!@5 3f\u0001mpA1;", (CharSequence) "zLb%(q!@5 3f\u0001mpA1;", 1117);
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[1] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[2] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[3] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[4] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      objectArray0[5] = (Object) "zLb%(q!@5 3f\u0001mpA1;";
      String string0 = StringUtils.join((Iterator<?>) null, "zLb%(q!@5 3f\u0001mpA1;");
      String string1 = StringUtils.join(objectArray0);
      String string2 = StringUtils.replace("zLb%(q!@5 3f\u0001mpA1;", (String) null, "zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;zLb%(q!@5 3f\u0001mpA1;", (-2221));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join(objectArray0, 'H', (-2221), 892);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2188()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEnd("p5t.346AB=_bT(cAj]9", "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int0 = StringUtils.length("p5t.346AB=_bT(cAj]9");
      int int1 = StringUtils.indexOf((CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM", (CharSequence) "The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      String string1 = "', is neither of type Map.Entry nor an Array";
      String string2 = StringUtils.reverseDelimited("', is neither of type Map.Entry nor an Array", 'j');
      boolean boolean0 = StringUtils.containsWhitespace("', is neither of type Map.Entry nor an Array");
      String string3 = StringUtils.replaceOnce("U9I=lL;c5@hY|1z(y", "', is neither of type Map.Entry nor an Array", "");
      String string4 = StringUtils.replaceOnce("Threshold must not be negative", "U9I=lL;c5@hY|1z(y", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("1lrS)D`~p7I(V\"");
      String string5 = StringUtils.join((Object[]) stringArray0);
      String string6 = StringUtils.chomp("UAr \"g>}H");
      int int2 = StringUtils.lastOrdinalIndexOf("1lrS)D`~p7I(V\"", "', is neither of type Map.Entry nor an Array", 2);
      String string7 = StringUtils.swapCase("', is neither of type Map.Entry nor an Array");
      String string8 = StringUtils.trimToNull("U9I=lL;c5@hY|1z(y");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      StringUtils.join((Object[]) stringArray0, "java.text.Normalizer", 2, 19);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}