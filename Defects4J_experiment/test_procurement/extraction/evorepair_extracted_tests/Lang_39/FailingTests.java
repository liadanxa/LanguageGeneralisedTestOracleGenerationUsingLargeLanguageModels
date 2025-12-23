// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Comparator;
import java.util.EnumSet;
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
import java.util.function.UnaryOperator;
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

public void test1908()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterType("Cyr5;E");
      String[] stringArray1 = StringUtils.splitByCharacterType("org.apache.commons.lang3.StringUtils");
      int int0 = StringUtils.lastIndexOf("yNL*/", 'U');
      String string0 = StringUtils.replaceChars("", 'U', '&');
      String string1 = StringUtils.reverse("[<(");
      String string2 = StringUtils.substringAfterLast("(<[", "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 5 vs 13
      StringUtils.replaceEach("bGOT", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1392()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[5] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1359()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "Windows";
      stringArray0[5] = "";
      stringArray0[6] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1534()  throws Throwable  {
    try {
      String string0 = StringUtils.removeStart("", "");
      String string1 = StringUtils.center("?V2", 1766);
      String[] stringArray0 = new String[6];
      stringArray0[0] = "TimeToLive of ";
      stringArray0[1] = string1;
      stringArray0[2] = "";
      stringArray0[4] = "?V2";
      stringArray0[5] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("TimeToLive of ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1316()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H");
      String string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545));
      String[] stringArray0 = new String[5];
      stringArray0[0] = "i(uY\"<zn7c|0;c";
      stringArray0[1] = "i(uY\"<zn7c|0;c";
      stringArray0[2] = "gPer%I6UOG.6(y16H";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2908()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "?vk]Y11NEZJC";
      stringArray0[1] = "(";
      stringArray0[2] = "?vk]Y11NEZJC";
      stringArray0[3] = "";
      stringArray0[4] = null;
      stringArray0[5] = "org.apache.commons.lang3.stringutils";
      stringArray0[6] = "";
      stringArray0[7] = "?vk]Y11NEZJC";
      stringArray0[8] = "(";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("(", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2147()  throws Throwable  {
    try {
      String string0 = StringUtils.remove("", 'v');
      String[] stringArray0 = new String[6];
      stringArray0[0] = "";
      stringArray0[1] = "Search and Replace array lengths don't match: O3*R ";
      String string1 = StringUtils.overlay("[L[L", "[L[L", (-2647), (-1675));
      String[] stringArray1 = new String[8];
      stringArray1[0] = "Search and Replace array lengths don't match: O3*R ";
      stringArray1[1] = "Search and Replace array lengths don't match: O3*R ";
      stringArray1[2] = "[L[L";
      stringArray1[3] = null;
      stringArray1[4] = "Search and Replace array lengths don't match: O3*R ";
      stringArray1[5] = "";
      stringArray1[6] = "Search and Replace array lengths don't match: O3*R ";
      stringArray1[7] = null;
      String string2 = StringUtils.center("[L[L[L[L", (int) 'v', "Search and Replace array lengths don't match: O3*R ");
      String string3 = StringUtils.substringAfterLast("Search and Replace array lengths don't match: O3*R ", "eY[");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 6 vs 8
      StringUtils.replaceEach("Strings must no* be null", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2732()  throws Throwable  {
    try {
      String string0 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545));
      String[] stringArray0 = new String[3];
      stringArray0[0] = "}XNT&/4S5{.sj";
      stringArray0[1] = "}XNT&/4S5{.sj";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("}XNT&/4S5{.sj", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2330()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("AYnA6+MFJ", "L", 65);
      String string0 = StringUtils.trimToNull("H 1H$&vGgme*&,,yLw");
      String[] stringArray1 = new String[5];
      stringArray1[0] = "AYnA6+MFJ";
      stringArray1[2] = "H 1H$&vGgme*&,,yLw";
      stringArray1[3] = "il";
      stringArray1[4] = " ";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("il", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2551()  throws Throwable  {
    try {
      String[] stringArray0 = new String[4];
      stringArray0[0] = "IllegalAccessException occurred during 1.6 backcompat code";
      stringArray0[1] = "IllegalAccessException occurred during 1.6 backcompat code";
      stringArray0[2] = "os/2";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("IllegalAccessException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1859()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H");
      String string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545));
      String[] stringArray0 = new String[5];
      stringArray0[0] = "i(uY\"<zn7c|0;c";
      stringArray0[1] = "i(uY\"<zn7c|0;c";
      stringArray0[2] = "gPer%I6UOG.6(y16H";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "";
      stringArray1[1] = "g,p";
      stringArray1[2] = "i(uY\"<zn7c|0;c";
      stringArray1[3] = "?y=n@q#t7idd6^&e";
      String string2 = "!/\\bTzkcjZrO-MA2Gp";
      stringArray1[4] = "!/\bTzkcjZrO-MA2Gp";
      stringArray1[5] = "";
      stringArray1[6] = "";
      stringArray1[7] = "";
      stringArray1[8] = "(_B0";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 5
      StringUtils.replaceEach("(_B0", stringArray1, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "Windows";
      stringArray0[5] = "";
      stringArray0[6] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[5] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test560()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf("", (String) null);
      int int1 = StringUtils.countMatches((String) null, "");
      String[] stringArray0 = new String[6];
      stringArray0[0] = null;
      stringArray0[1] = "5JV@,IQMQs";
      stringArray0[2] = "   ";
      stringArray0[3] = "5JV@,IQMQs";
      stringArray0[4] = "";
      stringArray0[5] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("   ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1131()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "Windows";
      stringArray0[5] = "";
      stringArray0[6] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test774()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H");
      String string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545));
      String[] stringArray0 = new String[3];
      stringArray0[1] = "i(uY\"<zn7c|0;c";
      stringArray0[2] = "gPer%I6UOG.6(y16H";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1613()  throws Throwable  {
    try {
      String string0 = StringUtils.removeStart("", "");
      String string1 = StringUtils.center("?V2", 1766);
      String[] stringArray0 = new String[24];
      stringArray0[0] = "TimeToLive of ";
      stringArray0[1] = string1;
      stringArray0[2] = "";
      stringArray0[4] = "?V2";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("?V2", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1386()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H");
      String string1 = StringUtils.substringBetween("i(uY\"<zn7c|0;c", "i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled");
      int int0 = StringUtils.indexOf("i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled");
      int int1 = StringUtils.countMatches("G)YI\"uB*Q6Gd%", (String) null);
      String string2 = StringUtils.overlay("i(uY\"<zn7c|0;c", "G)YI\"uB*Q6Gd%", (-1), (-1));
      String[] stringArray0 = new String[6];
      stringArray0[0] = "G)YI\"uB*Q6Gd%i(uY\"<zn7c|0;c";
      stringArray0[1] = "g&'!o.\"Q6c-+PJ!@m]*";
      stringArray0[2] = "defects4j.instrumentation.enabled";
      stringArray0[3] = "user.country";
      stringArray0[4] = "G)YI\"uB*Q6Gd%";
      stringArray0[5] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("g&'!o.\"Q6c-+PJ!@m]*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H");
      String string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545));
      String[] stringArray0 = new String[5];
      stringArray0[0] = "i(uY\"<zn7c|0;c";
      stringArray0[1] = "i(uY\"<zn7c|0;c";
      stringArray0[2] = "gPer%I6UOG.6(y16H";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("i(uY\"<zn7c|0;c", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test455()  throws Throwable  {
    try {
      String[] stringArray0 = new String[6];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "Od`x*jq43Bs";
      int int0 = StringUtils.lastIndexOfAny("", stringArray0);
      String string0 = StringUtils.overlay("The stripAccents(String) method is not supported until Java 1.6", "SecurityException occurred during 1.6 backcompat code", 0, 0);
      boolean boolean0 = StringUtils.isAlpha("<C^bX");
      String string1 = StringUtils.substringAfterLast("", "SecurityException occurred during 1.6 backcompat code");
      String[] stringArray1 = new String[8];
      stringArray1[0] = "java.awt.graphicsenv";
      stringArray1[1] = "";
      stringArray1[2] = "<C^bX";
      stringArray1[3] = "";
      stringArray1[4] = "<C^bX";
      stringArray1[5] = "SecurityException occurred during 1.6 backcompat codeThe stripAccents(String) method is not supported until Java 1.6";
      stringArray1[6] = "SecurityException occurred during 1.6 backcompat codeThe stripAccents(String) method is not supported until Java 1.6";
      stringArray1[7] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 6 vs 8
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat codeThe stripAccents(String) method is not supported until Java 1.6", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("");
      String string1 = StringUtils.uncapitalize("");
      String string2 = StringUtils.substringBetween("", "IQG&", "");
      int int0 = StringUtils.indexOf((String) null, "IQG&");
      int int1 = StringUtils.countMatches("IQG&", " is less than 0: ");
      String string3 = StringUtils.overlay("", "e@", (-1454), (-1454));
      String[] stringArray0 = new String[7];
      stringArray0[0] = "";
      stringArray0[1] = "Windows";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      stringArray0[5] = "";
      stringArray0[5] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Windows", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2677()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterType(";x=4*Xd");
      boolean boolean0 = StringUtils.isWhitespace(" L@OP^R^7UKzW");
      String[] stringArray1 = new String[9];
      stringArray1[0] = "[Defects4J_BugReport_Violation]";
      stringArray1[1] = ";x=4*Xd";
      stringArray1[2] = "[Nj&=H{1)N}L";
      stringArray1[3] = "java.vm.version";
      stringArray1[4] = ";x=4*Xd";
      stringArray1[5] = "sgrRi`";
      stringArray1[6] = "[Defects4J_BugReport_Violation]";
      stringArray1[7] = "?{l*a7oLTI=eW{jl<";
      stringArray1[8] = "IllegalArgumentException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: java.vm.version
      StringUtils.replaceEachRepeatedly("java.vm.version", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1670()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = "vOqT!";
      String string1 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[0] = "4";
      stringArray1[1] = "voqt!";
      stringArray1[2] = "voqt!";
      stringArray1[3] = "voqt!";
      stringArray1[4] = "vOqT!";
      stringArray1[5] = "voqt!";
      stringArray1[6] = "voqt!";
      stringArray1[7] = "voqt!";
      stringArray1[8] = "vOqT!";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: vOqT!
      StringUtils.replaceEachRepeatedly("vOqT!", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1283()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      stringArray0[5] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test897()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2362()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1633()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    }

public void test2976()  throws Throwable  {
    try {
      String string0 = StringUtils.mid("SecurityException occurred during 1.6 backcompat code", (-3356), (-3356));
      String string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code");
      String[] stringArray0 = new String[3];
      stringArray0[0] = null;
      stringArray0[1] = "fCLIxil-?T?G~:|2of";
      stringArray0[2] = "";
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "A`1ak");
      String[] stringArray2 = StringUtils.splitByCharacterTypeCamelCase("U7DL{{AyFxI*lA");
      boolean boolean0 = StringUtils.isAlphanumericSpace("_pjlmcxgqqxpi'p_e& *orlvi!                               ");
      String string2 = StringUtils.reverseDelimited("java.vm.name", 'v');
      int int0 = StringUtils.indexOfAnyBut(" vs ", "Index: ");
      String string3 = StringUtils.replaceEach("_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray2, stringArray2);
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                                *orlvi!", "");
      String[] stringArray3 = new String[3];
      stringArray3[0] = "Index: ";
      stringArray3[1] = "_pjlmcxgqqxpi'p_e&                               *orlvi! ";
      stringArray3[2] = "U7DL{{AyFxI*lA";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 3 vs 10
      StringUtils.replaceEach("_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray3, stringArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2507()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=");
      int int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6i5");
      boolean boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=");
      String string0 = "";
      String string1 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]");
      String[] stringArray0 = new String[5];
      stringArray0[0] = "";
      stringArray0[1] = "yNAdI_>43VP?$zPrV=";
      stringArray0[2] = "yNAdI_>43VP?$zPrV=";
      stringArray0[3] = "qN=6i5";
      stringArray0[4] = "";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "j}7jqop<gaeormalizer";
      stringArray1[1] = "j}7jqop<gaeormalizer";
      stringArray1[2] = "";
      stringArray1[3] = "";
      stringArray1[4] = "";
      stringArray1[5] = "qN=6i5";
      stringArray1[6] = "";
      stringArray1[7] = "[Defects4J_BugReport_Violation]";
      stringArray1[8] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 5 vs 9
      StringUtils.replaceEach("qZ:hlU}P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2315()  throws Throwable  {
    try {
      String string0 = "lzMFnC?P";
      String string1 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      stringArray0[4] = "lzMFnC?P";
      stringArray0[5] = "lzMFnC?P";
      stringArray0[6] = "lzMFnC?P";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[8] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: SecurityException occurred during 1.6 backcompat code
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2246()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.containsOnly((String) null, (String) null);
      int int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=");
      boolean boolean1 = StringUtils.isWhitespace("qrt6");
      String string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "boolean");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = "qZ:hlU}P";
      stringArray0[2] = "j}7jqop<gaeormalizer";
      stringArray0[3] = "4";
      stringArray0[4] = "qrt6";
      stringArray0[5] = null;
      stringArray0[6] = "[Defects4J_BugReport_Violation]";
      stringArray0[7] = null;
      stringArray0[8] = "yNAdI_>43VP?$zPrV=";
      String[] stringArray1 = new String[8];
      stringArray1[0] = "4";
      stringArray1[1] = "[Defects4J_BugReport_Violation]";
      String[] stringArray2 = new String[1];
      stringArray2[0] = "apBXvK";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 1
      StringUtils.replaceEach("apBXvK", stringArray1, stringArray2);
    }

public void test1499()  throws Throwable  {
    try {
      String string0 = StringUtils.strip("`=_r+'=X#", "");
      String string1 = StringUtils.replaceOnce("", "jhTj49", "`=_r+'=X#");
      boolean boolean0 = StringUtils.containsAny("user.dir", "");
      String string2 = StringUtils.defaultString("g(|@*BRwe", ">TCj)SM-qlAe^");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "g(|@*BRwe";
      stringArray0[1] = "[Defects4J_BugReport_Violation]";
      stringArray0[2] = "-sHrv |{gk_iKT,#";
      stringArray0[3] = "";
      stringArray0[4] = "[Defects4J_BugReport_Violation]";
      stringArray0[5] = "`=_r+'=X#";
      stringArray0[6] = "`=_r+'=X#";
      stringArray0[7] = ">TCj)SM-qlAe^";
      stringArray0[8] = "";
      String string3 = StringUtils.replaceEachRepeatedly("C%", stringArray0, stringArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: g(|@*BRwe
      StringUtils.replaceEachRepeatedly("g(|@*BRwe", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1883()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=");
      int int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6s:");
      boolean boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=");
      String string0 = "";
      String string1 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]");
      String[] stringArray0 = new String[5];
      stringArray0[0] = "";
      stringArray0[1] = "yNAdI_>43VP?$zPrV=";
      stringArray0[2] = "yNAdI_>43VP?$zPrV=";
      stringArray0[3] = "qN=6s:";
      stringArray0[4] = "";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "j}7jqop<gaeormalizer";
      stringArray1[1] = "j}7jqop<gaeormalizer";
      stringArray1[2] = "";
      stringArray1[3] = "";
      stringArray1[4] = "";
      stringArray1[5] = "qN=6s:";
      stringArray1[6] = "";
      stringArray1[7] = "[Defects4J_BugReport_Violation]";
      stringArray1[8] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 5 vs 9
      StringUtils.replaceEach("qZ:hlU}

public void test2366()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}

public void test2288()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2482()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2634()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      int int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("voqt!", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2814()  throws Throwable  {
    try {
      int int0 = (-3356);
      String string0 = StringUtils.uncapitalize("A`1ak");
      String string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code");
      String[] stringArray0 = new String[3];
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "gm#dfM");
      String[] stringArray2 = StringUtils.splitByCharacterTypeCamelCase("org.apache.commons.lang3.ClassUtils");
      boolean boolean0 = StringUtils.isAlphanumericSpace("A`1ak");
      char char0 = 'v';
      String string2 = StringUtils.reverseDelimited("The String must not be empty", 'v');
      int int1 = StringUtils.indexOfAnyBut("org.apache.commons.lang3.CharUtils", "The String must not be empty");
      String string3 = "$qwxB5g2_R?n?";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 11 vs 3
      StringUtils.replaceEach("$qwxB5g2_R?n?", stringArray2, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1937()  throws Throwable  {
    try {
      String string0 = "x=4*d";
      String[] stringArray0 = StringUtils.splitByCharacterType("x=4*d");
      String string1 = StringUtils.getCommonPrefix(stringArray0);
      String[] stringArray1 = new String[13];
      stringArray1[0] = "java.text.Normalizer$Form";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 5 vs 13
      StringUtils.replaceEach("java.text.Normalizer$Form", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1607()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.containsOnly((String) null, (String) null);
      int int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=");
      boolean boolean1 = StringUtils.isWhitespace("qrt6");
      String string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "r,{w/NxSBBIAzPC");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = "qZ:hlU}P";
      stringArray0[2] = "j}7jqop<gaeormalizer";
      stringArray0[3] = "4";
      stringArray0[4] = "qrt6";
      stringArray0[5] = null;
      stringArray0[6] = "r,{w/NxSBBIAzPC";
      stringArray0[7] = null;
      stringArray0[8] = "yNAdI_>43VP?$zPrV=";
      String[] stringArray1 = new String[8];
      stringArray1[0] = "4";
      stringArray1[1] = "r,{w/NxSBBIAzPC";
      stringArray1[2] = "defects4j.instrumentation.enabled";
      stringArray1[3] = "4";
      stringArray1[4] = "qrt6";
      stringArray1[5] = "qN=6s:";
      stringArray1[6] = "4";
      String string1 = "icFx,yRoF4qaZ*:";
      stringArray1[7] = "icFx,yRoF4qaZ*:";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 8
      StringUtils.replaceEach("r,{w/NxSBBIAzPC", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1142()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=");
      int int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6s:");
      boolean boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=");
      String string0 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]");
      String[] stringArray0 = new String[5];
      stringArray0[0] = "";
      stringArray0[1] = "yNAdI_>43VP?$zPrV=";
      stringArray0[2] = "yNAdI_>43VP?$zPrV=";
      stringArray0[3] = "qN=6s:";
      stringArray0[4] = "";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "j}7jqop<gaeormalizer";
      stringArray1[1] = "j}7jqop<gaeormalizer";
      stringArray1[2] = "";
      stringArray1[3] = "";
      stringArray1[4] = "";
      stringArray1[5] = "qN=6s:";
      stringArray1[6] = "";
      stringArray1[7] = "[Defects4J_BugReport_Violation]";
      stringArray1[8] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 5 vs 9
      StringUtils.replaceEach("qZ:hlU}P", stringArray0, stringArray1);
    }

public void test1565()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1592()  throws Throwable  {
    try {
      String[] stringArray0 = new String[2];
      stringArray0[0] = "}";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("}

public void test3414()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2287()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[8];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "...";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("...", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3398()  throws Throwable  {
    try {
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2134()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3213()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultString("m2KKM:2&m5U", "F$3nm^uk+lWWBMAz");
      String string1 = StringUtils.right("IllegalAccessException occurred during 1.6 backcompat code", (-2533));
      String[] stringArray0 = new String[8];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "F$3nm^uk+lWWBMAz";
      stringArray0[3] = "IllegalAccessException occurred during 1.6 backcompat code";
      stringArray0[4] = "IllegalAccessException occurred during 1.6 backcompat code";
      stringArray0[5] = "F$3nm^uk+lWWBMAz";
      stringArray0[6] = "F$3nm^uk+lWWBMAz";
      stringArray0[7] = "`+[M";
      String[] stringArray1 = new String[1];
      stringArray1[0] = "m2KKM:2&m5U";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 1
      StringUtils.replaceEach("F$3nm^uk+lWWBMAz", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1736()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2884()  throws Throwable  {
    try {
      String[] stringArray0 = new String[10];
      stringArray0[4] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1527()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.defaultString("+)", "1x\u0000");
      String[] stringArray0 = new String[4];
      String[] stringArray1 = new String[8];
      stringArray1[0] = "1x\u0000";
      stringArray1[1] = ",^/k";
      stringArray1[2] = "+)";
      stringArray1[3] = "+)";
      stringArray1[4] = "1x\u0000";
      stringArray1[5] = "+)";
      stringArray1[6] = "1x\u0000";
      stringArray1[7] = "1x\u0000";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 4 vs 8
      StringUtils.replaceEach("+)", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test900()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf((String) null, (String) null, (-1233));
      boolean boolean0 = StringUtils.contains((String) null, (String) null);
      String string0 = StringUtils.defaultString((String) null, "+7 Z,W6b");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "+7 Z,W6b";
      int int1 = StringUtils.countMatches("kDh8L", "TG<52NMz?");
      int int2 = StringUtils.indexOfAnyBut("+7 Z,W6b", "u27;%9/<ijD_U(JlV|c!]}Tg");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("+7 Z,W6b", stringArray0, stringArray0);
    }

public void test1013()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToNull("ZG]'d=3w!G4~cQ.");
      String[] stringArray0 = new String[23];
      stringArray0[0] = "<z)akpRvuq-/;";
      stringArray0[1] = "ZG]'d=3w!G4~cQ.";
      stringArray0[2] = "<z)akpRvuq-/;";
      stringArray0[3] = "ZG]'d=3w!G4~cQ.";
      stringArray0[0] = "ZG]'d=3w!G4~cQ.";
      stringArray0[5] = "ZG]'d=3w!G4~cQ.";
      stringArray0[6] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("<z)akpRvuq-/;", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test315()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("voqt!", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test723()  throws Throwable  {
    try {
      String string0 = StringUtils.defaultString("C=", "R");
      String[] stringArray0 = new String[8];
      stringArray0[0] = "C=";
      stringArray0[1] = "C=";
      stringArray0[2] = "R";
      stringArray0[3] = "R";
      stringArray0[4] = "R";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("C=", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1089()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test313()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}

public void test1446()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test140()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("[Defects4J_BugReport_Violation]", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test680()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[1] = null;
      String string1 = "Q2lV\\";
      int int1 = StringUtils.countMatches(stringArray0[0], "Q2lV");
      String string2 = "x69/X\\z6";
      int int2 = StringUtils.indexOfAnyBut("x69/Xz6", stringArray0[1]);
      String[] stringArray1 = new String[2];
      stringArray1[0] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 6 vs 2
      StringUtils.replaceEach("Q2lV", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1247()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1319()  throws Throwable  {
    try {
      String[] stringArray0 = new String[2];
      stringArray0[0] = "jhTj49";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1201()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1007()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String[] stringArray0 = new String[3];
      stringArray0[0] = "java.class.pathvk_H";
      String string0 = "The character must not be null";
      stringArray0[1] = "The character must not be null";
      stringArray0[2] = "java.class.pathvk_H";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: java.class.pathvk_H
      StringUtils.replaceEachRepeatedly("java.class.pathvk_H", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1134()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      String[] stringArray1 = new String[3];
      stringArray1[0] = "_cnl`\u0003ye.wrk";
      stringArray1[1] = "The stripAccents(String) method is not supported until Java 1.6";
      stringArray1[2] = "?)HYZ.-a*";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 3
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test546()  throws Throwable  {
    try {
      String[] stringArray0 = Locale.getISOLanguages();
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test155()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 1 vs 9
      StringUtils.replaceEach("voqt!", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test95()  throws Throwable  {
    try {
      String string0 = "_m0lQgfp+>lJK";
      int int0 = StringUtils.countMatches("_m0lQgfp+>lJK", "_m0lQgfp+>lJK");
      int int1 = (-483);
      String string1 = StringUtils.substring("_m0lQgfp+>lJK", 13, (-483));
      String[] stringArray0 = new String[3];
      stringArray0[0] = "_m0lQgfp+>lJK";
      stringArray0[1] = "_m0lQgfp+>lJK";
      stringArray0[2] = "_m0lQgfp+>lJK";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: _m0lQgfp+>lJK
      StringUtils.replaceEachRepeatedly("_m0lQgfp+>lJK", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test899()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      String[] stringArray1 = new String[1];
      stringArray1[0] = "`=_r+'=X#";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: `=_r+'=X#
      StringUtils.replaceEachRepeatedly("`=_r+'=X#", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}

public void test1134()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      String[] stringArray1 = new String[3];
      stringArray1[0] = "_cnl`\u0003ye.wrk";
      stringArray1[1] = "The stripAccents(String) method is not supported until Java 1.6";
      stringArray1[2] = "?)HYZ.-a*";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 3
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test155()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 1 vs 9
      StringUtils.replaceEach("voqt!", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4714()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3260()  throws Throwable  {
    try {
      String[] stringArray0 = new String[11];
      stringArray0[0] = ", Length: ";
      stringArray0[1] = ", Length: ";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach(", Length: ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5382()  throws Throwable  {
    try {
      String[] stringArray0 = new String[5];
      stringArray0[0] = "4nr";
      String[] stringArray1 = new String[5];
      stringArray1[0] = "4nr";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("4nr", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3823()  throws Throwable  {
    try {
      String string0 = "jav/.vesion";
      String string1 = StringUtils.replaceChars("jav/.vesion", "jav/.vesion", "ode");
      String string2 = "uqEM,TmiSbhm)G;N#";
      String[] stringArray0 = new String[6];
      stringArray0[0] = "jav/.vesion";
      stringArray0[1] = "ode";
      stringArray0[2] = "jav/.vesion";
      stringArray0[3] = "ode";
      stringArray0[3] = "jav/.vesion";
      stringArray0[5] = "odee";
      String[] stringArray1 = new String[1];
      stringArray1[0] = "jav/.vesion";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 6 vs 1
      StringUtils.replaceEach("uqEM,TmiSbhm)G;N#", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2926()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[3] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("Minimum abbreviation width is 4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3132()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.INDEX_NOT_FOUND;
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[23] = "6backcompatcode";
      stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5691()  throws Throwable  {
    try {
      String[] stringArray0 = new String[10];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5060()  throws Throwable  {
    try {
      String[] stringArray0 = new String[1];
      stringArray0[0] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*
      StringUtils.replaceEachRepeatedly("N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5244()  throws Throwable  {
    try {
      String[] stringArray0 = new String[5];
      stringArray0[0] = "Hh}'Ot*%@^";
      stringArray0[1] = "Hh}'Ot*%@^";
      stringArray0[2] = "Hh}'Ot*%@^";
      stringArray0[3] = "Hh}'Ot*%@^";
      stringArray0[4] = "Hh}'Ot*%@^";
      String string0 = StringUtils.replaceEach("Hh}'Ot*%@^", stringArray0, stringArray0);
      boolean boolean0 = StringUtils.endsWith("TimeToLive of ", "Hh}

public void test3132()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.INDEX_NOT_FOUND;
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[23] = "6backcompatcode";
      stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5691()  throws Throwable  {
    try {
      String[] stringArray0 = new String[10];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5060()  throws Throwable  {
    try {
      String[] stringArray0 = new String[1];
      stringArray0[0] = "N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*
      StringUtils.replaceEachRepeatedly("N[$RZa^N<Mqjv;lN[$RZa^N<Mqjv;lsda-ut(i3t{*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5244()  throws Throwable  {
    try {
      String[] stringArray0 = new String[5];
      stringArray0[0] = "Hh}'Ot*%@^";
      stringArray0[1] = "Hh}'Ot*%@^";
      stringArray0[2] = "Hh}'Ot*%@^";
      stringArray0[3] = "Hh}'Ot*%@^";
      stringArray0[4] = "Hh}'Ot*%@^";
      String string0 = StringUtils.replaceEach("Hh}

public void test147()  throws Throwable  {
    try {
      String string0 = StringUtils.removeEndIgnoreCase("d^Ug_", "d^Ug_");
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("d^Ug_", "d^Ug_", (-2171));
      TreeSet<String> treeSet0 = new TreeSet<String>();
      boolean boolean0 = treeSet0.add("d^Ug_");
      boolean boolean1 = treeSet0.contains("");
      boolean boolean2 = treeSet0.add("d^Ug_");
      PriorityQueue<String> priorityQueue0 = new PriorityQueue<String>((SortedSet<? extends String>) treeSet0);
      boolean boolean3 = priorityQueue0.add("d^Ug_");
      boolean boolean4 = priorityQueue0.add("");
      String string1 = StringUtils.join((Iterable<?>) priorityQueue0, "");
      String[] stringArray1 = StringUtils.splitPreserveAllTokens("d^Ug_", "d^Ug_", 0);
      String[] stringArray2 = StringUtils.split("java.vm.specification.name", '{');
      String[] stringArray3 = StringUtils.stripAll(stringArray1, "");
      String string2 = StringUtils.reverse(")S+r6$");
      boolean boolean5 = StringUtils.endsWithIgnoreCase("d^Ug_d^Ug_", "");
      char[] charArray0 = new char[7];
      charArray0[0] = '{';
      charArray0[1] = '{';
      charArray0[2] = '{';
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 6 vs 1
      StringUtils.replaceEachRepeatedly("r", stringArray1, stringArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4309()  throws Throwable  {
    try {
      String[] stringArray0 = new String[1];
      stringArray0[0] = "em,tmisbhh(cs~u";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: em,tmisbhh(cs~u
      StringUtils.replaceEachRepeatedly("em,tmisbhh(cs~u", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      stringArray0[5] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2680()  throws Throwable  {
    try {
      String[] stringArray0 = new String[2];
      stringArray0[0] = "4nr";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("4nr", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2316()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[3] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1910()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[3] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test18_dup2()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2680()  throws Throwable  {
    try {
      String[] stringArray0 = new String[2];
      stringArray0[0] = "4nr";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("4nr", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2289()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3084()  throws Throwable  {
    try {
      String[] stringArray0 = new String[3];
      stringArray0[0] = "Nxg$Ac6";
      stringArray0[1] = "Nxg$Ac6";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("Nxg$Ac6", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3882()  throws Throwable  {
    try {
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4551()  throws Throwable  {
    try {
      String[] stringArray0 = new String[13];
      stringArray0[0] = "defects4j.instr)mentation.enabled";
      stringArray0[1] = "defects4j.instr)mentation.enabled";
      stringArray0[2] = "defects4j.instr)mentation.enabled";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("defects4j.instr)mentation.enabled", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4324()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[8] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5125()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4914()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2073()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.equalsIgnoreCase("lzMFnC?P", "lzMFnC?P");
      String string1 = " is less than 0: ";
      String[] stringArray0 = new String[8];
      stringArray0[0] = "lzMFnC?P";
      String string2 = "p!~SX ~Bo8p33j{ zn";
      stringArray0[1] = "p!~SX ~Bo8p33j{ zn";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = " is less than 0: ";
      stringArray0[4] = " is less than 0: ";
      stringArray0[5] = " is less than 0: ";
      stringArray0[6] = "lzMFnC?P";
      stringArray0[7] = "4y3aCbTPgZEcn";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0:  is less than 0: 
      StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3501()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4451()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isAlphanumeric("lzMFnC?P");
      String string1 = " is less than 0: ";
      String[] stringArray0 = new String[8];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = " is less than 0: ";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = " is less than 0: ";
      stringArray0[4] = " is less than 0: ";
      stringArray0[5] = " is less than 0: ";
      stringArray0[6] = "lzMFnC?P";
      stringArray0[7] = "4y3aCbTPgZEcn";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0:  is less than 0: 
      StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4602()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[10];
      stringArray0[0] = "lzMFnC?P";
      String[] stringArray1 = new String[4];
      stringArray1[0] = "lzMFnC?P";
      stringArray1[1] = "lzMFnC?P";
      stringArray1[2] = "lzMFnC?P";
      stringArray1[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 10 vs 4
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4390()  throws Throwable  {
    try {
      String string0 = StringUtils.deleteWhitespace("$/}#M");
      String string1 = StringUtils.lowerCase("$/}#M");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "$/}#M";
      stringArray0[1] = "T[l0LE-1Xn(!y";
      stringArray0[0] = "$/}#M";
      stringArray0[3] = "$/}

public void test2073()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.equalsIgnoreCase("lzMFnC?P", "lzMFnC?P");
      String string1 = " is less than 0: ";
      String[] stringArray0 = new String[8];
      stringArray0[0] = "lzMFnC?P";
      String string2 = "p!~SX ~Bo8p33j{ zn";
      stringArray0[1] = "p!~SX ~Bo8p33j{ zn";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = " is less than 0: ";
      stringArray0[4] = " is less than 0: ";
      stringArray0[5] = " is less than 0: ";
      stringArray0[6] = "lzMFnC?P";
      stringArray0[7] = "4y3aCbTPgZEcn";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0:  is less than 0: 
      StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3501()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4451()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isAlphanumeric("lzMFnC?P");
      String string1 = " is less than 0: ";
      String[] stringArray0 = new String[8];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = " is less than 0: ";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = " is less than 0: ";
      stringArray0[4] = " is less than 0: ";
      stringArray0[5] = " is less than 0: ";
      stringArray0[6] = "lzMFnC?P";
      stringArray0[7] = "4y3aCbTPgZEcn";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0:  is less than 0: 
      StringUtils.replaceEachRepeatedly(" is less than 0: ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4602()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[10];
      stringArray0[0] = "lzMFnC?P";
      String[] stringArray1 = new String[4];
      stringArray1[0] = "lzMFnC?P";
      stringArray1[1] = "lzMFnC?P";
      stringArray1[2] = "lzMFnC?P";
      stringArray1[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 10 vs 4
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4390()  throws Throwable  {
    try {
      String string0 = StringUtils.deleteWhitespace("$/}#M");
      String string1 = StringUtils.lowerCase("$/}#M");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "$/}#M";
      stringArray0[1] = "T[l0LE-1Xn(!y";
      stringArray0[0] = "$/}

public void test3501()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4602()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[10];
      stringArray0[0] = "lzMFnC?P";
      String[] stringArray1 = new String[4];
      stringArray1[0] = "lzMFnC?P";
      stringArray1[1] = "lzMFnC?P";
      stringArray1[2] = "lzMFnC?P";
      stringArray1[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 10 vs 4
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOf("fGA:s", (String) null, 0);
      boolean boolean0 = StringUtils.isAlphanumeric("fGA:s");
      String string0 = StringUtils.substring("user.home", 0);
      String string1 = "@|~z _9wS";
      String string2 = StringUtils.substring("@|~z _9wS", (-1));
      String[] stringArray0 = new String[8];
      stringArray0[0] = "S";
      stringArray0[1] = "fGA:s";
      stringArray0[2] = "user.home";
      String string3 = "normalize";
      stringArray0[3] = "normalize";
      stringArray0[4] = "user.home";
      stringArray0[5] = "QJ+Akn48{QqU9pdf7";
      stringArray0[6] = "user.home";
      stringArray0[7] = "@|~z _9wS";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: QJ+Akn48{QqU9pdf7
      StringUtils.replaceEachRepeatedly("QJ+Akn48{QqU9pdf7", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup3()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2117()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4359()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("TJ", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3932()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "W";
      stringArray0[4] = "W";
      stringArray1[2] = "W";
      stringArray1[3] = "W";
      stringArray1[4] = "W";
      stringArray1[5] = "W";
      stringArray1[6] = "W";
      stringArray1[7] = "W";
      stringArray1[8] = "W";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("W", stringArray1, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4006()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "W";
      stringArray1[1] = "W";
      stringArray1[2] = "W";
      stringArray1[3] = "W";
      stringArray1[4] = "W";
      stringArray1[5] = "W";
      stringArray1[6] = "W";
      stringArray1[7] = "W";
      stringArray1[8] = "W";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("W", stringArray1, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      int int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("voqt!", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4058()  throws Throwable  {
    try {
      String[] stringArray0 = new String[7];
      stringArray0[0] = "K6yNx*T<5FBxP_";
      stringArray0[1] = "K6yNx*T<5FBxP_";
      stringArray0[2] = "K6yNx*T<5FBxP_";
      stringArray0[3] = "K6yNx*T<5FBxP_";
      stringArray0[4] = "K";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("K", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4007()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4298()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4100()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2529()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      String[] stringArray1 = new String[1];
      stringArray1[0] = "K6yNx*T<5FBxP_";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 1
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3156()  throws Throwable  {
    try {
      String[] stringArray0 = new String[7];
      stringArray0[0] = "K6yNx*T<5FBxP_";
      stringArray0[1] = "K6yNx*T<5FBxP_";
      stringArray0[2] = "K6yNx*T<5FBxP_";
      stringArray0[3] = "K6yNx*T<5FBxP_";
      stringArray0[4] = "K";
      stringArray0[5] = "K";
      stringArray0[6] = "Cannot get the toString of a null identity";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: K6yNx*T<5FBxP_
      StringUtils.replaceEachRepeatedly("K6yNx*T<5FBxP_", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2630()  throws Throwable  {
    try {
      String[] stringArray0 = new String[8];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4522()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2210()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceChars("voqt!", "voqt!", "voqt!");
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      int int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: DBSDPO4@',-
      StringUtils.replaceEachRepeatedly("DBSDPO4@',-", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2880()  throws Throwable  {
    try {
      String[] stringArray0 = new String[7];
      stringArray0[0] = "K6yNx*T<5FBxP_";
      stringArray0[1] = "K6yNx*T<5FBxP_";
      stringArray0[2] = "K6yNx*T<5FBxP_";
      stringArray0[3] = "K";
      stringArray0[4] = "K";
      stringArray0[5] = "K";
      stringArray0[6] = "java.io.tmpdir";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: K6yNx*T<5FBxP_
      StringUtils.replaceEachRepeatedly("K6yNx*T<5FBxP_", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3385()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      boolean boolean0 = StringUtils.isNotEmpty("lzMFnC?P");
      String[] stringArray0 = new String[9];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[2] = "lzMFnC?P";
      stringArray0[3] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4649()  throws Throwable  {
    try {
      String string0 = "v";
      String string1 = StringUtils.removeEnd("v", "v");
      String[] stringArray0 = new String[5];
      stringArray0[0] = "";
      stringArray0[1] = "p{InCombiningDiacriticalMarks}+";
      stringArray0[2] = "";
      stringArray0[3] = "p{InCombiningDiacriticalMarks}+";
      stringArray0[4] = "v";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: p{InCombiningDiacriticalMarks}+
      StringUtils.replaceEachRepeatedly("p{InCombiningDiacriticalMarks}+", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4571()  throws Throwable  {
    try {
      String[] stringArray0 = Locale.getISOLanguages();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      StringUtils.replaceEachRepeatedly("InvocationTargetException occurred during 1.6 backcompat codehQU^Q", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3226()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      String[] stringArray1 = new String[3];
      stringArray1[0] = "6g";
      stringArray1[1] = "peo";
      stringArray1[2] = "Z";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 3
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1783()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4");
      String string0 = StringUtils.lowerCase("vOqT!");
      String[] stringArray1 = new String[9];
      stringArray1[1] = "voqt!";
      String string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("Nsn&h", "4");
      int int1 = StringUtils.indexOfAnyBut(stringArray1[0], "oLp");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: DBSDPO4@',-
      StringUtils.replaceEachRepeatedly("DBSDPO4@',-", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test960()  throws Throwable  {
    try {
      String[] stringArray0 = new String[3];
      stringArray0[0] = "`cMAqS";
      stringArray0[1] = "`cMAqS";
      stringArray0[2] = "`cMAqS";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: `cMAqS
      StringUtils.replaceEachRepeatedly("`cMAqS", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test727()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToNull("WXo");
      String string1 = StringUtils.substringBefore("WXo", "");
      boolean boolean0 = StringUtils.startsWithIgnoreCase("", "WXo");
      Class<String> class0 = String.class;
      ServiceLoader<String> serviceLoader0 = ServiceLoader.loadInstalled(class0);
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "java.ext.dirs";
      stringArray0[2] = "";
      stringArray0[3] = "WXo";
      stringArray0[4] = " ";
      stringArray0[5] = "java.ext.dirs";
      stringArray0[6] = "WXo";
      stringArray0[7] = "WXo";
      stringArray0[8] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: java.ext.dirs
      StringUtils.replaceEachRepeatedly("java.ext.dirs", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test683()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      String[] stringArray1 = StringUtils.split(";h", (String) null, 0);
      String[] stringArray2 = new String[9];
      stringArray2[0] = ",ZJl1Q";
      stringArray2[1] = "_pjlmcxgqqxpi'p_e&     *orlvi!                           ";
      stringArray2[2] = "_pjlmcxgqqxpi'p_e&     *orlvi!                           ";
      stringArray2[3] = null;
      stringArray2[4] = "jhTj49";
      stringArray2[5] = ";";
      stringArray2[6] = ";h";
      stringArray2[7] = ";h";
      stringArray2[8] = "`=_r+'=X#";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 1 vs 9
      StringUtils.replaceEachRepeatedly(",ZJl1Q", stringArray1, stringArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test181()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf((String) null, (String) null, (-1233));
      boolean boolean0 = StringUtils.contains((String) null, (String) null);
      String string0 = StringUtils.removeEndIgnoreCase("3R]3cabe", "3R]3cabe");
      String[] stringArray0 = new String[0];
      String string1 = StringUtils.replaceEachRepeatedly("3R]3cabe", stringArray0, stringArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 1059
      StringUtils.join((Object[]) stringArray0, '[', 1059, 2043);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("`cMAqS", (-1274), "R9n#Vt=Z`Vd5g+N");
      String string1 = StringUtils.removeEnd("8!", "");
      String string2 = StringUtils.chomp("Z");
      Stack<Object> stack0 = new Stack<Object>();
      ListIterator<Object> listIterator0 = stack0.listIterator();
      String string3 = StringUtils.join((Iterator<?>) listIterator0, "`cMAqS");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "g |o{]A:";
      stringArray0[1] = "Z";
      stringArray0[2] = "Z";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: g |o{]A:
      StringUtils.replaceEachRepeatedly("g |o{]A:", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      stringArray0[5] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2612()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("`cMAqS", (-1274), "R9n#Vt=Z`Vd5g+N");
      String string1 = StringUtils.removeEnd("8!", "");
      String string2 = StringUtils.chomp("Z");
      Stack<Object> stack0 = new Stack<Object>();
      ListIterator<Object> listIterator0 = stack0.listIterator();
      String string3 = StringUtils.join((Iterator<?>) listIterator0, "`cMAqS");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "g |o{]A:";
      stringArray0[1] = "Z";
      stringArray0[2] = "Z";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: g |o{]A:
      StringUtils.replaceEachRepeatedly("g |o{]A:", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup4()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3061()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[5] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5139()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf((String) null, (String) null, (-1233));
      boolean boolean0 = StringUtils.contains((String) null, (String) null);
      String[] stringArray0 = new String[41];
      stringArray0[0] = "+7 Z,W6b";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("+7 Z,W6b", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3163()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf((String) null, (String) null, (-1233));
      String[] stringArray0 = new String[8];
      stringArray0[0] = "U3Ga_d1RB8&!e;ZyC|g";
      stringArray0[1] = "V6spelNX2/]*Q";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("V6spelNX2/]*Q", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4200()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String string1 = StringUtils.trimToNull("lzMFnC?P");
      String string2 = StringUtils.stripStart("M>", " vs .language");
      String[] stringArray0 = new String[22];
      stringArray0[0] = "securityexception occurred during 1.6 backcompat code";
      stringArray0[3] = "M>";
      String[] stringArray1 = StringUtils.stripAll(stringArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("M>", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5658()  throws Throwable  {
    try {
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5439()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5800()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      String string0 = "";
      String string1 = "Minimum abbreviation width with offset is 7";
      String[] stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7");
      String string2 = StringUtils.rightPad("", 225);
      String string3 = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 1
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5889()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3771()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("6backcompatcode", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5538()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5613()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3386()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5390()  throws Throwable  {
    try {
      String[] stringArray0 = new String[13];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5881()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[4];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "lzMFnC?P";
      stringArray0[2] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4672()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4));
      String string0 = StringUtils.repeat("6backcompatcodek|", (String) null, (-4));
      String string1 = "\\u000";
      String string2 = StringUtils.replaceChars(string1, 'J', 'J');
      String[] stringArray0 = new String[8];
      stringArray0[0] = null;
      stringArray0[1] = "H!>r9:CZV7";
      stringArray0[2] = "6backcompatcodek|";
      stringArray0[3] = null;
      stringArray0[4] = string2;
      stringArray0[5] = "z;UH";
      stringArray0[6] = "6backcompatcodek|";
      stringArray0[7] = string2;
      String[] stringArray1 = new String[4];
      stringArray1[0] = "6backcompatcodek|";
      stringArray1[1] = string1;
      stringArray1[2] = string2;
      stringArray1[3] = "z;UH";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 4
      StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2331()  throws Throwable  {
    try {
      char[] charArray0 = new char[8];
      charArray0[0] = ')';
      charArray0[1] = 'Y';
      charArray0[3] = '';
      String[] stringArray0 = new String[2];
      stringArray0[0] = " +";
      stringArray0[1] = "Strings must not be null";
      String[] stringArray1 = new String[2];
      stringArray1[0] = " ";
      stringArray1[1] = " +";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: Strings must not be null
      StringUtils.replaceEachRepeatedly("Strings must not be null", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test366()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      String string0 = "GMh=1.*";
      String[] stringArray0 = new String[2];
      stringArray0[0] = "GMh=1.*";
      stringArray0[1] = "q5H{U('*:iept";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: GMh=1.*
      StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test263()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      String[] stringArray1 = new String[2];
      stringArray1[0] = null;
      stringArray1[1] = string1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 2
      StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, 32);
      String string1 = StringUtils.leftPad((String) null, 32, '>');
      String string2 = StringUtils.upperCase((String) null);
      boolean boolean0 = StringUtils.isWhitespace((String) null);
      String[] stringArray0 = new String[4];
      stringArray0[0] = null;
      stringArray0[1] = null;
      stringArray0[2] = null;
      stringArray0[3] = "";
      String string3 = StringUtils.replaceEach((String) null, stringArray0, stringArray0);
      String string4 = StringUtils.chop((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Strings must not be null
      StringUtils.getLevenshteinDistance("6n", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.defaultString((String) null, "x4");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "[Defects4J_BugReport_Violation]";
      stringArray0[1] = null;
      stringArray0[2] = "x4";
      stringArray0[3] = "x4";
      stringArray0[4] = null;
      stringArray0[5] = "x4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("x4", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2101()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test5800()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      String string0 = "";
      String string1 = "Minimum abbreviation width with offset is 7";
      String[] stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7");
      String string2 = StringUtils.rightPad("", 225);
      String string3 = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 9 vs 1
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3771()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[5] = "Minimum abbreviation width is 4";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("6backcompatcode", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5538()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5613()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3386()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5390()  throws Throwable  {
    try {
      String[] stringArray0 = new String[13];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5881()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[4];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "lzMFnC?P";
      stringArray0[2] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4672()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4));
      String string0 = StringUtils.repeat("6backcompatcodek|", (String) null, (-4));
      String string1 = "\\u000";
      String string2 = StringUtils.replaceChars(string1, 'J', 'J');
      String[] stringArray0 = new String[8];
      stringArray0[0] = null;
      stringArray0[1] = "H!>r9:CZV7";
      stringArray0[2] = "6backcompatcodek|";
      stringArray0[3] = null;
      stringArray0[4] = string2;
      stringArray0[5] = "z;UH";
      stringArray0[6] = "6backcompatcodek|";
      stringArray0[7] = string2;
      String[] stringArray1 = new String[4];
      stringArray1[0] = "6backcompatcodek|";
      stringArray1[1] = string1;
      stringArray1[2] = string2;
      stringArray1[3] = "z;UH";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 4
      StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2331()  throws Throwable  {
    try {
      char[] charArray0 = new char[8];
      charArray0[0] = ')';
      charArray0[1] = 'Y';
      charArray0[3] = '';
      String[] stringArray0 = new String[2];
      stringArray0[0] = " +";
      stringArray0[1] = "Strings must not be null";
      String[] stringArray1 = new String[2];
      stringArray1[0] = " ";
      stringArray1[1] = " +";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: Strings must not be null
      StringUtils.replaceEachRepeatedly("Strings must not be null", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test366()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      String string0 = "GMh=1.*";
      String[] stringArray0 = new String[2];
      stringArray0[0] = "GMh=1.*";
      stringArray0[1] = "q5H{U('*:iept";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: GMh=1.*
      StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test263()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      String[] stringArray1 = new String[2];
      stringArray1[0] = null;
      stringArray1[1] = string1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 2
      StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, 32);
      String string1 = StringUtils.leftPad((String) null, 32, '>');
      String string2 = StringUtils.upperCase((String) null);
      boolean boolean0 = StringUtils.isWhitespace((String) null);
      String[] stringArray0 = new String[4];
      stringArray0[0] = null;
      stringArray0[1] = null;
      stringArray0[2] = null;
      stringArray0[3] = "";
      String string3 = StringUtils.replaceEach((String) null, stringArray0, stringArray0);
      String string4 = StringUtils.chop((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Strings must not be null
      StringUtils.getLevenshteinDistance("6n", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5538()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[6] = "6backcompatcode";
      stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{";
      stringArray0[8] = "Minimum abbreviation width is 4";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5613()  throws Throwable  {
    try {
      int int0 = StringUtils.INDEX_NOT_FOUND;
      String string0 = StringUtils.deleteWhitespace("6 backcompat code");
      int int1 = StringUtils.length("6 backcompat code");
      String string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ");
      String[] stringArray0 = new String[28];
      stringArray0[0] = "6 backcompat code";
      stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ";
      stringArray0[16] = "6backcompatcode";
      stringArray0[4] = "6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3386()  throws Throwable  {
    try {
      String[] stringArray0 = new String[9];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      stringArray0[7] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5390()  throws Throwable  {
    try {
      String[] stringArray0 = new String[13];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5881()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[4];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "lzMFnC?P";
      stringArray0[2] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4672()  throws Throwable  {
    try {
      int int0 = StringUtils.indexOf("6backcompatcodek|", "6backcompatcodek|", (-4));
      String string0 = StringUtils.repeat("6backcompatcodek|", (String) null, (-4));
      String string1 = "\\u000";
      String string2 = StringUtils.replaceChars(string1, 'J', 'J');
      String[] stringArray0 = new String[8];
      stringArray0[0] = null;
      stringArray0[1] = "H!>r9:CZV7";
      stringArray0[2] = "6backcompatcodek|";
      stringArray0[3] = null;
      stringArray0[4] = string2;
      stringArray0[5] = "z;UH";
      stringArray0[6] = "6backcompatcodek|";
      stringArray0[7] = string2;
      String[] stringArray1 = new String[4];
      stringArray1[0] = "6backcompatcodek|";
      stringArray1[1] = string1;
      stringArray1[2] = string2;
      stringArray1[3] = "z;UH";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 4
      StringUtils.replaceEachRepeatedly("H!>r9:CZV7", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2331()  throws Throwable  {
    try {
      char[] charArray0 = new char[8];
      charArray0[0] = ')';
      charArray0[1] = 'Y';
      charArray0[3] = '';
      String[] stringArray0 = new String[2];
      stringArray0[0] = " +";
      stringArray0[1] = "Strings must not be null";
      String[] stringArray1 = new String[2];
      stringArray1[0] = " ";
      stringArray1[1] = " +";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: Strings must not be null
      StringUtils.replaceEachRepeatedly("Strings must not be null", stringArray1, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test366()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      String string0 = "GMh=1.*";
      String[] stringArray0 = new String[2];
      stringArray0[0] = "GMh=1.*";
      stringArray0[1] = "q5H{U('*:iept";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: GMh=1.*
      StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test263()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      String[] stringArray1 = new String[2];
      stringArray1[0] = null;
      stringArray1[1] = string1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 2
      StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, 32);
      String string1 = StringUtils.leftPad((String) null, 32, '>');
      String string2 = StringUtils.upperCase((String) null);
      boolean boolean0 = StringUtils.isWhitespace((String) null);
      String[] stringArray0 = new String[4];
      stringArray0[0] = null;
      stringArray0[1] = null;
      stringArray0[2] = null;
      stringArray0[3] = "";
      String string3 = StringUtils.replaceEach((String) null, stringArray0, stringArray0);
      String string4 = StringUtils.chop((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Strings must not be null
      StringUtils.getLevenshteinDistance("6n", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}!", stringArray0, stringArray0);
    }

public void test5390()  throws Throwable  {
    try {
      String[] stringArray0 = new String[13];
      stringArray0[1] = "SecurityException occurred during 1.6 backcompat code";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5881()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToEmpty("lzMFnC?P");
      String[] stringArray0 = new String[4];
      stringArray0[0] = "lzMFnC?P";
      stringArray0[1] = "lzMFnC?P";
      stringArray0[2] = "lzMFnC?P";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("lzMFnC?P", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test366()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      String string0 = "GMh=1.*";
      String[] stringArray0 = new String[2];
      stringArray0[0] = "GMh=1.*";
      stringArray0[1] = "q5H{U('*:iept";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: GMh=1.*
      StringUtils.replaceEachRepeatedly("GMh=1.*", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test263()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      String[] stringArray1 = new String[2];
      stringArray1[0] = null;
      stringArray1[1] = string1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 8 vs 2
      StringUtils.replaceEachRepeatedly("TJ", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test59()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, 32);
      String string1 = StringUtils.leftPad((String) null, 32, '>');
      String string2 = StringUtils.upperCase((String) null);
      boolean boolean0 = StringUtils.isWhitespace((String) null);
      String[] stringArray0 = new String[4];
      stringArray0[0] = null;
      stringArray0[1] = null;
      stringArray0[2] = null;
      stringArray0[3] = "";
      String string3 = StringUtils.replaceEach((String) null, stringArray0, stringArray0);
      String string4 = StringUtils.chop((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Strings must not be null
      StringUtils.getLevenshteinDistance("6n", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = StringUtils.EMPTY;
      String[] stringArray0 = new String[20];
      stringArray0[0] = "";
      stringArray0[1] = "a";
      stringArray0[2] = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEachRepeatedly("os.name", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      int int0 = StringUtils.lastIndexOf("x4", "x4", 1415);
      boolean boolean0 = StringUtils.contains((String) null, "x4");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      String string0 = StringUtils.join(objectArray0, '$', 3198, 0);
      String string1 = StringUtils.deleteWhitespace((String) null);
      int int1 = StringUtils.length("java.version");
      String string2 = StringUtils.substringBeforeLast("TJ", (String) null);
      String[] stringArray0 = new String[8];
      stringArray0[0] = "TJ";
      stringArray0[1] = "TJ";
      stringArray0[2] = "TJ";
      stringArray0[3] = null;
      stringArray0[4] = "bV])OZl';$2$l.}!";
      stringArray0[5] = "bV])OZl';$2$l.}!";
      stringArray0[6] = "TJ";
      stringArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("bV])OZl';$2$l.}

public void test18_dup5()  throws Throwable  {
    try {
      String string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#");
      String[] stringArray0 = new String[3];
      stringArray0[0] = "jhTj49";
      stringArray0[1] = "jhTj49";
      String string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m");
      String string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0);
      int int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L");
      int int1 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringUtils.replaceEach("jhTj49", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}