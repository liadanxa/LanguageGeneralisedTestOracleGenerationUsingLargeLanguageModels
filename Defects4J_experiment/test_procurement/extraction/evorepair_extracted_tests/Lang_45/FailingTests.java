// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.lang.WordUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test15821()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15685()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15229()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '\u0092';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14988()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("m1)r<", 948, 3406, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13877()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11953()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10212()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.capitalizeFully("2%+(zP^");
      String string1 = WordUtils.abbreviate("", 2883, 1860, "");
      String string2 = WordUtils.abbreviate_orig(" ", (-967), 0, "java.endorsed.dirs");
      String string3 = WordUtils.capitalize("", charArray0);
      String string4 = WordUtils.capitalize("2%+(zP^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("org.apache.commons.lang.WordUtils", 1860, 1860, "=L<[0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15385()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      String string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 13, (-2), "l30?<Fn;\"G/40 \u0000T");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", 1315, 693, "l30?<Fn;\"G/40 \u0000T");
    }

public void test9671()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("kbxEIN-", 1, 1, "T_9+");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("kbxEIN-", 28, 28, "T_9+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16552()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 10, 10, " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16335()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-1609), 75, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 32, 75, "Z,@=]syY^&ec");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1328()  throws Throwable  {
    try {
      int int0 = 0;
      String string0 = WordUtils.wrap(" ", 0, " ", true);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -379
      WordUtils.abbreviate(" ", (-379), (-379), " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      String string0 = WordUtils.wrap("", 2455);
      String string1 = WordUtils.uncapitalize("AP$^>F24'");
      String string2 = WordUtils.abbreviate_orig("aP$^>F24'", 0, 0, "AP$^>F24'");
      String string3 = WordUtils.abbreviate_orig("HP-UX", 0, 0, "x(Ft]kW");
      String string4 = WordUtils.capitalize("HP-UX");
      String string5 = WordUtils.wrap("", 0);
      String string6 = WordUtils.wrap("", 2, "5;E,cBpFl.(5Br|J%!", true);
      String string7 = WordUtils.uncapitalize("OUSdgVGYE|8a^o,sD:`");
      String string8 = WordUtils.wrap("aP$^>F24'", (-892));
      String string9 = WordUtils.wrap("", 0);
      String string10 = WordUtils.capitalize("x(Ft]kW");
      String string11 = WordUtils.uncapitalize("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("java.version", 2455, 0, "x(Ft]kW");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      int int0 = 0;
      String string0 = WordUtils.wrap(" ", 0, " ", true);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -379
      WordUtils.abbreviate(" ", (-379), (-2724), " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("kbIN-", 2888, 2888, "kbIN-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test311()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("kbxEIN-", 2883, 2883, "kbxEIN-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test16()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("kbIN-", 2888, 2888, "kbIN-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test311()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("kbxEIN-", 2883, 2883, "kbxEIN-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20173()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("Minimum abbreviation width with offset is 7", 15, 113, "l30?sFn)\"G/40v/3j");
      String string2 = WordUtils.swapCase("l30?sFn)\"G/40v/3j");
      String string3 = WordUtils.initials("4z8M&w}lKGb[");
      char[] charArray0 = new char[7];
      String string4 = WordUtils.uncapitalize("", charArray0);
      String string5 = WordUtils.capitalize(")c-yN<Qi|2", charArray0);
      String string6 = WordUtils.abbreviate_orig("", 1627, 14, "-v$(C!c4 6)XM(@VE");
      String string7 = WordUtils.initials("");
      String string8 = WordUtils.uncapitalize(")c-yN<Qi|2", charArray0);
      String string9 = WordUtils.wrap("1.6", (-1917), "", false);
      String string10 = WordUtils.initials("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("-hx~", 16, 11, "");
    }

public void test19810()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20011()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19692()  throws Throwable  {
    try {
      char[] charArray0 = new char[8];
      charArray0[0] = '+';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("{ ?05iJ5", '+', '+', "eptD4#0}1&7Dv/3j");
    }

public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1849()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26812()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate_orig("", 0, 0, " ");
      String string4 = WordUtils.abbreviate_orig("", 0, 0, " ");
      String string5 = WordUtils.abbreviate_orig(" ", (-13), 2, "0|Ki5");
      String string6 = WordUtils.capitalize("");
      String string7 = WordUtils.capitalizeFully("");
      String string8 = WordUtils.abbreviate("", (-1), (-205), "8*WpcYl jXcu=4b1(");
      String string9 = WordUtils.wrap("", 32, "", true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("@'N6efuByd1", 256, (-2391), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26721()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate("", 14, 2, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 2, 14, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26701()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ");
      String string4 = WordUtils.abbreviate_orig("", (-2123), 0, " ");
      String string5 = WordUtils.initials("");
      String string6 = WordUtils.abbreviate("", (-2123), (-2123), "line.separator");
      String string7 = WordUtils.capitalize("");
      String string8 = WordUtils.capitalizeFully("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v.J", 51, 0, " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26695()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig("defects4j.instrumentation.enabled", (-1), 256, "iFC");
      String string2 = WordUtils.wrap("CD", 5);
      String string3 = WordUtils.abbreviate("", 1152, 1152, "CD");
      String string4 = WordUtils.abbreviate_orig("", (-1), 1924, "D3aY&");
      WordUtils wordUtils0 = new WordUtils();
      char[] charArray0 = new char[0];
      String string5 = WordUtils.initials("", charArray0);
      String string6 = WordUtils.capitalizeFully((String) null);
      char[] charArray1 = new char[3];
      charArray1[0] = 'Y';
      charArray1[1] = '!';
      charArray1[2] = 'a';
      String string7 = WordUtils.capitalizeFully("", charArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 4310, 1307, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26266()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ");
      String string4 = WordUtils.initials("");
      String string5 = WordUtils.wrap("[", 0, "", false);
      String string6 = WordUtils.capitalize("org.apache.commons.lang.WordUtils");
      String string7 = WordUtils.abbreviate((String) null, 48, 16, "");
      String string8 = WordUtils.capitalize("");
      String string9 = WordUtils.capitalizeFully("");
      String string10 = WordUtils.abbreviate((String) null, 0, 51, "");
      String string11 = WordUtils.wrap("java.specification.name", 11, "4Gw", false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("java.runtime.version", 48, (-2123), " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21158()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      char[] charArray0 = new char[6];
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ");
      String string4 = WordUtils.abbreviate_orig("", (-2123), 0, " ");
      String string5 = WordUtils.abbreviate_orig("", (-797), 0, "");
      String string6 = WordUtils.abbreviate_orig("NP_O#vu)zLp", (-2123), 2, "");
      String string7 = WordUtils.initials("");
      String string8 = WordUtils.abbreviate_orig("", 1, (-2013), "[");
      String string9 = WordUtils.swapCase(" ");
      String string10 = WordUtils.initials("", charArray0);
      String string11 = WordUtils.abbreviate("NP_O#vu)zLp", 0, (-1), "%");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("java.vm.name", 88, 731, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18901()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig("defects4j.instrumentation.enabled", (-1), 256, "iF51");
      String string2 = WordUtils.abbreviate("", 256, 5, "defects4j.instrumentation.enabled");
      String string3 = WordUtils.abbreviate("", 1152, 1152, "");
      String string4 = WordUtils.abbreviate(" ", (-1), (-1), "");
      String string5 = WordUtils.capitalize("");
      String string6 = WordUtils.capitalizeFully("iF51");
      String string7 = WordUtils.abbreviate_orig("If51", (-1), (-1), "");
      String string8 = WordUtils.abbreviate("", (-439), 913, "If51");
      String string9 = WordUtils.wrap("", 5, "If51", false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("1.6", 5, (-1), "Q16[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18878()  throws Throwable  {
    try {
      String string0 = WordUtils.capitalizeFully("");
      String string1 = WordUtils.capitalizeFully(" ");
      String string2 = WordUtils.abbreviate_orig(" ", 0, 0, "");
      String string3 = WordUtils.abbreviate_orig("", 37, (-2123), " ");
      String string4 = WordUtils.abbreviate_orig("", (-2123), 37, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 1065, 1203, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3090()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate(" ", (-240), 0, " ");
      String string1 = WordUtils.uncapitalize(" ");
      char[] charArray0 = new char[6];
      charArray0[0] = '2';
      charArray0[1] = 'Z';
      charArray0[3] = 'S';
      charArray0[4] = '6';
      charArray0[5] = 'Q';
      String string2 = WordUtils.abbreviate(" ", 0, 'S', "-Q~|<};");
      WordUtils wordUtils0 = new WordUtils();
      String string3 = WordUtils.capitalize("acr0L7x/7/&aB8Z<");
      String string4 = WordUtils.uncapitalize(" ", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 2, 2, "-Q~|<}

public void test470()  throws Throwable  {
    try {
      char[] charArray0 = new char[2];
      charArray0[0] = '>';
      charArray0[1] = '>';
      String string0 = WordUtils.capitalizeFully("Irix", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.capitalizeFully((String) null, charArray0);
      String string2 = WordUtils.initials((String) null, (char[]) null);
      String string3 = WordUtils.abbreviate_orig("Irix", 0, 0, "U,M00H=p!y,2?%6[At");
      String string4 = WordUtils.wrap("cj+o%]P9|* w ", 1492, "Irix", true);
      String string5 = WordUtils.capitalizeFully("Irix", charArray0);
      String string6 = WordUtils.capitalize("Irix", charArray0);
      String string7 = WordUtils.abbreviate("cj+o%]P9|* w ", 2, (-1061), (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("U,M00H=p!y,2?%6[At", 1492, 1492, "WsL73Y!C+r;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test274()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      String string0 = WordUtils.capitalizeFully("", charArray0);
      String string1 = WordUtils.wrap("", 145);
      char[] charArray1 = new char[9];
      charArray1[0] = 'K';
      charArray1[1] = 'y';
      charArray1[2] = '-';
      charArray1[3] = 'y';
      charArray1[4] = '`';
      charArray1[5] = 'S';
      charArray1[6] = 'S';
      charArray1[7] = 'y';
      charArray1[8] = 'S';
      String string2 = WordUtils.initials((String) null, charArray1);
      String string3 = WordUtils.swapCase("");
      String string4 = WordUtils.initials("6NIn-8YtVc^e:v7 L", charArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("^I7pqpSx{JZ$r-C", 145, (-1), (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test259()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      String string0 = WordUtils.initials("org.aache.commons.lang.WrdUtils", charArray0);
      String string1 = WordUtils.capitalizeFully("org.aache.commons.lang.WrdUtils");
      String string2 = WordUtils.swapCase("os.version");
      char[] charArray1 = new char[5];
      charArray1[0] = 'S';
      charArray1[1] = 'S';
      charArray1[2] = 'S';
      charArray1[3] = 'S';
      charArray1[4] = 'D';
      String string3 = WordUtils.uncapitalize("o", charArray1);
      String string4 = WordUtils.abbreviate((String) null, 2, 95, "org.aache.commons.lang.WrdUtils");
      String string5 = WordUtils.capitalizeFully("OS.VERSION");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 31
      WordUtils.abbreviate_orig("F&.[/<aJk_R-&Fb", 31, (-3012), "[Defects4J_BugReport_Violaion]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test44()  throws Throwable  {
    try {
      char[] charArray0 = new char[2];
      charArray0[0] = 'T';
      charArray0[1] = '\"';
      String string0 = WordUtils.initials("qqNFJ{k;R", charArray0);
      String string1 = WordUtils.capitalizeFully("q");
      String string2 = WordUtils.swapCase("_(;Yf5");
      String string3 = WordUtils.uncapitalize("Q", charArray0);
      String string4 = WordUtils.abbreviate("", 2, (-3012), "");
      String string5 = WordUtils.capitalizeFully("java.vm.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1932
      WordUtils.abbreviate_orig("#ZZE7{Yryd", (-1932), (-1932), "F&.[/<aJk_R-&Fb");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0);
      String string6 = WordUtils.initials("EptD4#0}1&7Dv/3j");
      String string7 = WordUtils.abbreviate_orig("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs");
      String string8 = WordUtils.capitalize(" ", charArray0);
      String string9 = WordUtils.capitalize("javajava.endorsed.dirs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 64, (-2943), "javajava.endorsed.dirs");
    }

public void test44()  throws Throwable  {
    try {
      char[] charArray0 = new char[2];
      charArray0[0] = 'T';
      charArray0[1] = '\"';
      String string0 = WordUtils.initials("qqNFJ{k;R", charArray0);
      String string1 = WordUtils.capitalizeFully("q");
      String string2 = WordUtils.swapCase("_(;Yf5");
      String string3 = WordUtils.uncapitalize("Q", charArray0);
      String string4 = WordUtils.abbreviate("", 2, (-3012), "");
      String string5 = WordUtils.capitalizeFully("java.vm.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1932
      WordUtils.abbreviate_orig("#ZZE7{Yryd", (-1932), (-1932), "F&.[/<aJk_R-&Fb");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0);
      String string6 = WordUtils.initials("EptD4#0}

public void test24_dup1()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup1()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19622()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      WordUtils wordUtils1 = new WordUtils();
      String string1 = WordUtils.wrap("YejBzj]Ay$ferF[7", 111);
      String string2 = WordUtils.wrap("w@_U0t2vWAQ'u4P_.", 390, "ssQWaM6wI", true);
      String string3 = WordUtils.abbreviate_orig("", 4, 4, "");
      String string4 = WordUtils.abbreviate_orig("", 182, 6, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("java.vendor.url", 182, 4, "");
    }

public void test20278()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j");
      String string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "4.9");
      String string3 = WordUtils.swapCase("`^%HlE[");
      String string4 = WordUtils.capitalizeFully("`^%hLe[");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("`^%HlE[", 1195, 1195, "`^%HlE[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20230()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j");
      char[] charArray0 = new char[7];
      charArray0[0] = '$';
      charArray0[1] = 'j';
      charArray0[2] = 'j';
      charArray0[3] = '$';
      charArray0[4] = '3';
      charArray0[5] = 'j';
      charArray0[6] = '7';
      String string2 = WordUtils.initials("", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 1245, 2, "k ohx5h?#1-\"Xq");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20035()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ");
      String string2 = WordUtils.swapCase("");
      String string3 = WordUtils.uncapitalize("");
      String string4 = WordUtils.initials("", (char[]) null);
      String string5 = WordUtils.wrap("", 0);
      String string6 = WordUtils.capitalize("", (char[]) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("jr", 1178, 2, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19924()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate("", 43, 64, "l30?sFn)\"G/40v/3j");
      String string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 43, "4.9");
      String string3 = WordUtils.swapCase("`^%HlE[");
      String string4 = WordUtils.capitalizeFully("`^%hLe[");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19824()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ");
      String string2 = WordUtils.swapCase("");
      String string3 = WordUtils.uncapitalize("");
      String string4 = WordUtils.initials("", (char[]) null);
      String string5 = WordUtils.wrap("", 0);
      String string6 = WordUtils.capitalize("", (char[]) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("jr", 4, 2, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19826()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j");
      String string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "`^%HlE[");
      String string3 = WordUtils.swapCase("`^%HlE[");
      String string4 = WordUtils.capitalizeFully("`^%hLe[");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3056()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j");
      String string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "4.9");
      String string3 = WordUtils.swapCase("`^%HlE[");
      String string4 = WordUtils.capitalizeFully("`^%hLe[");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3886()  throws Throwable  {
    try {
      int int0 = (-343);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -343
      WordUtils.abbreviate("?(:IyT3 lCc#,]", (-343), (-343), "?(:IyT3 lCc#,]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test104()  throws Throwable  {
    try {
      String string0 = WordUtils.swapCase("}%uJ&I{+3k%t");
      String string1 = WordUtils.wrap("user.name", 2, "}%uJ&I{+3k%t", true);
      String string2 = WordUtils.capitalize("!!dGEnX1X7");
      char[] charArray0 = new char[4];
      char char0 = '+';
      charArray0[0] = '+';
      char char1 = '\\';
      charArray0[1] = '\\';
      charArray0[2] = '+';
      char char2 = '0';
      charArray0[3] = '0';
      String string3 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0);
      String string4 = WordUtils.capitalize("");
      WordUtils wordUtils0 = new WordUtils();
      String string5 = WordUtils.capitalizeFully("@qv'n*nLL");
      String string6 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0);
      String string7 = WordUtils.capitalizeFully("", charArray0);
      String string8 = WordUtils.abbreviate((String) null, (-2217), 2, "user.name");
      String string9 = WordUtils.uncapitalize("GN/+;");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2217
      WordUtils.abbreviate("GN/+;", (-2217), (-2217), "AIX");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup2()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup2()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27162()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I");
      String string2 = WordUtils.abbreviate_orig("woT=/I", (-1), (-1), "");
      char[] charArray0 = new char[0];
      String string3 = WordUtils.initials("woT=/I", charArray0);
      String string4 = WordUtils.abbreviate_orig("", 598, (-1), (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("@T$B|f5", 598, (-1), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24253()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), 53, "woT=/9I");
      String string2 = WordUtils.initials(" ");
      String string3 = WordUtils.abbreviate("", 53, 5, "woT=/9I");
      char[] charArray0 = new char[9];
      charArray0[0] = 'l';
      charArray0[1] = 'r';
      String string4 = WordUtils.capitalize("#(i6", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("woT=/9I", 53, (-251), "defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23192()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I");
      String string2 = WordUtils.abbreviate_orig("", (-1), (-312), "");
      char[] charArray0 = new char[0];
      String string3 = WordUtils.initials("", charArray0);
      String string4 = WordUtils.abbreviate("", (-1), (-312), "");
      String string5 = WordUtils.uncapitalize("l30?sFn)\"G/40v/3j");
      String string6 = WordUtils.swapCase("Hg-36BXl");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("!CW", 983, 4, "<?Nc");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19345()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I");
      String string2 = WordUtils.initials(" ");
      String string3 = WordUtils.initials("woT=/9I");
      String string4 = WordUtils.abbreviate("", 21, (-1), "l30?sFn)\"G/40v/3j");
      String string5 = WordUtils.capitalize("woT=/9I");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("9c@)", 2776, (-1), "w");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19157()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I");
      String string2 = WordUtils.initials(" ");
      String string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I");
      String string4 = WordUtils.capitalize("<z^/XdK");
      char[] charArray0 = new char[3];
      charArray0[0] = 'j';
      charArray0[1] = 'r';
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("4.9", 21, 2, "9c@)");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18998()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I");
      String string2 = WordUtils.initials(" ");
      String string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I");
      String string4 = WordUtils.capitalize("<z^/XdK");
      String string5 = WordUtils.abbreviate((String) null, 2, (-1), "");
      String string6 = WordUtils.capitalize("");
      String string7 = WordUtils.abbreviate("woT=/9I", 5, 1953, (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 1953, 25, "java.specification.name");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18964()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I");
      String string2 = WordUtils.abbreviate_orig("", (-1), (-1090), "woT=/I");
      String string3 = WordUtils.wrap("", 1);
      String string4 = WordUtils.abbreviate("woT=/I", 1, 1, "");
      String string5 = WordUtils.uncapitalize("");
      String string6 = WordUtils.swapCase("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("<?Nc", 983, 983, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18867()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I");
      String string2 = WordUtils.initials(" ");
      String string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I");
      String string4 = WordUtils.capitalize("<z^/XdK");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("woT=/9I", 99, (-1), "*e7?xJ1;_{U1+bDh");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test28161()  throws Throwable  {
    try {
      char[] charArray0 = new char[10];
      charArray0[7] = 'm';
      String string0 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0);
      String string1 = WordUtils.capitalizeFully(".y7+_~#tcc ");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = "";
      String string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "");
      int int0 = 3;
      String string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys");
      int int1 = 335;
      String string5 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22468()  throws Throwable  {
    try {
      char[] charArray0 = new char[10];
      charArray0[7] = 'm';
      String string0 = ".y7+_~#tCC ";
      String string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0);
      String string2 = WordUtils.capitalizeFully(".y7+_~#tcc ");
      WordUtils wordUtils0 = new WordUtils();
      String string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "");
      int int0 = 3;
      String string4 = WordUtils.wrap("", (int) 'm');
      int int1 = 335;
      String string5 = "";
      String string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig("#jDX]ys", 335, 'm', "#jDX]ys");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22260()  throws Throwable  {
    try {
      char[] charArray0 = new char[9];
      charArray0[7] = 'm';
      String string0 = ".y7+_~#tCC ";
      String string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0);
      String string2 = WordUtils.capitalizeFully(".y7+_~#tcc ");
      WordUtils wordUtils0 = new WordUtils();
      String string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "");
      int int0 = 3;
      String string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys");
      int int1 = 335;
      String string5 = "";
      String string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22235()  throws Throwable  {
    try {
      char[] charArray0 = new char[10];
      charArray0[0] = 'm';
      String string0 = " ";
      String string1 = WordUtils.capitalizeFully(" ", charArray0);
      String string2 = WordUtils.capitalizeFully(" ");
      WordUtils wordUtils0 = new WordUtils();
      String string3 = WordUtils.initials(" ");
      char[] charArray1 = new char[0];
      String string4 = WordUtils.uncapitalize("] J&*$y3]Ju\"/-_I/9B", charArray1);
      String string5 = WordUtils.abbreviate_orig(" ", (-708), 36, "W");
      int int0 = 3;
      String string6 = WordUtils.abbreviate_orig("] J&*$y3]Ju\"/-_I/9B", 3, 3, "] J&*$y3]Ju\"/-_I/9B");
      String string7 = "*%UJ(y";
      int int1 = 335;
      String string8 = "";
      String string9 = WordUtils.abbreviate_orig("", 32, 32, " ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig(" ", 335, 'm', " ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22227()  throws Throwable  {
    try {
      char[] charArray0 = new char[10];
      charArray0[7] = 'm';
      String string0 = ".y7+_~#tCC ";
      String string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0);
      String string2 = WordUtils.capitalizeFully(".y7+_~#tcc ");
      WordUtils wordUtils0 = new WordUtils();
      int int0 = (-708);
      int int1 = 36;
      String string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "");
      String string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys");
      int int2 = 32;
      String string5 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21961()  throws Throwable  {
    try {
      char[] charArray0 = new char[10];
      charArray0[7] = 'm';
      String string0 = ".y7+_~#tCC ";
      String string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0);
      String string2 = WordUtils.capitalizeFully(".y7+_~#tcc ");
      WordUtils wordUtils0 = new WordUtils();
      String string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "");
      int int0 = 3;
      String string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys");
      int int1 = 335;
      String string5 = "";
      String string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 335
      WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test27073()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25777()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 279, 279, "eptD4#0}

public void test27073()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25777()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}

public void test712()  throws Throwable  {
    try {
      String string0 = WordUtils.wrap("", 2455);
      String string1 = WordUtils.uncapitalize("AP$^>F24'");
      String string2 = WordUtils.abbreviate_orig("aP$^>F24'", 0, 0, "AP$^>F24'");
      String string3 = WordUtils.abbreviate("aP$^>F24'", 2, (-1), "WiwSV>)(\u0007:i@5xrt");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("AP$^>F24'", 110, 1072, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32_dup1()  throws Throwable  {
    try {
      String string0 = WordUtils.initials("");
      char[] charArray0 = new char[1];
      charArray0[0] = '4';
      String string1 = WordUtils.capitalizeFully("", charArray0);
      String string2 = WordUtils.capitalize("Tkw!C", charArray0);
      String string3 = WordUtils.initials("Tkw!C");
      String string4 = WordUtils.wrap("", 0);
      String string5 = WordUtils.wrap("", 1902, "", true);
      String string6 = WordUtils.abbreviate("h+jDs 2woT+9g|'rkk{", 0, 0, "Tkw!C");
      String string7 = WordUtils.capitalize("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("vPN>GZ5PHvL0", 1902, 0, "h+jDs 2woT+9g|'rkk{");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0);
      String string6 = WordUtils.initials("EptD4#0}

public void test24_dup3()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup3()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test743()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2829()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = "}k./N4>)At^CL\\2WR";
      WordUtils wordUtils0 = new WordUtils();
      int int0 = (-258);
      String string2 = "`,";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -258
      WordUtils.abbreviate("l30?sFn)\"G/40v/3j", (-258), (-258), "`,");
    }

public void test2331()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      int int0 = (-399);
      String string1 = WordUtils.initials("l30?sFn)\"G/40v/3j", charArray0);
      String string2 = WordUtils.initials("l30?sFn)\"G/40v/3j");
      int int1 = (-2438);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -399
      WordUtils.abbreviate("l", (-399), (-2438), "Windows");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4585()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5684()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40v/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5735()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("`OnpReP5tQG>|<PR/(", '+', (-393), "eptD4#0}

public void test794()  throws Throwable  {
    try {
      char[] charArray0 = new char[7];
      charArray0[0] = 't';
      charArray0[1] = 'k';
      charArray0[2] = 'K';
      charArray0[3] = ';';
      int int0 = 13;
      String string0 = "ZFGQZeWKcq";
      String string1 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq");
      int int1 = (-1151);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      WordUtils.abbreviate(" is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test568()  throws Throwable  {
    try {
      char[] charArray0 = new char[7];
      charArray0[0] = 't';
      charArray0[1] = 'k';
      charArray0[2] = 'K';
      charArray0[3] = ';';
      String string0 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      WordUtils.abbreviate(" is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup4()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup4()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23360()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-5), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-5), 575, "");
      String string5 = WordUtils.abbreviate("", 2039, 2039, "");
      String string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R");
      String string7 = WordUtils.initials("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("@mDc)", 575, 178, "org.apache.commons.lang.WordUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20299()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), (-1), "");
      String string5 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("hmMaY=sc:iL!R", 22, '\u0000', "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20115()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string5 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("hmMaY=sc:iL!R", 22, 575, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6964()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string5 = WordUtils.abbreviate((String) null, 2039, 2039, (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("Java.vendor", 2039, (-1), "|% tw<|&768))5F\"");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6910()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("hmMaY=sc:iL!R", 22, 575, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6730()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string4 = WordUtils.abbreviate("", 2039, 2039, "");
      String string5 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R");
      String string6 = WordUtils.capitalizeFully("_-x");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 575, 575, "&O");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6135()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string5 = WordUtils.abbreviate((String) null, 2039, 2039, (String) null);
      String string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R");
      String string7 = WordUtils.capitalizeFully("_-x");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 575, 575, "&O");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5869()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string5 = WordUtils.abbreviate("", 4, 575, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("_-x o>!sH/IJr)", 2039, 4, ") ^L~[>\u0007Qy>");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5220()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      String string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "");
      String string5 = WordUtils.abbreviate((String) null, 2039, 2039, (String) null);
      String string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("nvI(o%a?q)", 248, 17, "nvI(o%a?q)");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23511()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22515()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}

public void test12740()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[1] = '\u0000';
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.capitalizeFully("");
      String string2 = WordUtils.capitalize("java.vendor");
      String string3 = WordUtils.abbreviate_orig("", (-351), (-1), "");
      int int0 = 575;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), (-351), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11754()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      String string1 = WordUtils.abbreviate_orig(" ", 1, 743, "");
      String string2 = WordUtils.abbreviate("", 1765, 1765, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(";_b", 30, 1, " ");
    }

public void test24_dup5()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup5()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22128()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!3)iu$.5y_ybs;");
      char[] charArray0 = new char[2];
      charArray0[1] = '\u0000';
      String string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22086()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C");
      char[] charArray0 = new char[2];
      charArray0[0] = '\\';
      charArray0[1] = ',';
      String string3 = WordUtils.uncapitalize("", charArray0);
      String string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
      String string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 10, 1326, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20726()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;");
      char[] charArray0 = new char[2];
      charArray0[1] = '\u0000';
      String string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22170()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21401()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test17522()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18561()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.capitalizeFully("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("HN", 32, 1326, "&");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1616()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      String string0 = " +UK";
      String string1 = WordUtils.initials(" +UK", charArray0);
      String string2 = WordUtils.swapCase("PZ0");
      int int0 = (-372);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -372
      WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1178()  throws Throwable  {
    try {
      WordUtils wordUtils0 = new WordUtils();
      String string0 = WordUtils.swapCase("WDz%n$P");
      String string1 = WordUtils.wrap(" ", 679, (String) null, true);
      String string2 = "defects4j.instrumentation.enabled";
      String string3 = WordUtils.capitalize("defects4j.instrumentation.enabled");
      String string4 = ";>uugCwKvh52Pi;h#n";
      char[] charArray0 = new char[9];
      charArray0[0] = 'u';
      charArray0[1] = 'L';
      charArray0[2] = ']';
      charArray0[3] = 'R';
      charArray0[4] = ',';
      charArray0[5] = 'S';
      charArray0[6] = '8';
      charArray0[7] = 'b';
      charArray0[8] = 'L';
      String string5 = WordUtils.initials(";>uugCwKvh52Pi;h#n", charArray0);
      int int0 = 0;
      String string6 = WordUtils.abbreviate(" <", 0, 0, " <");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 98
      WordUtils.abbreviate_orig(" ", 'b', 'L', " <");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = WordUtils.swapCase("file.separator");
      int int0 = 794;
      String string1 = WordUtils.wrap("", 794);
      String string2 = "";
      String string3 = WordUtils.swapCase("");
      String string4 = WordUtils.capitalizeFully("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 144
      WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0);
      String string6 = WordUtils.initials("EptD4#0}1&7Dv/3j");
      String string7 = WordUtils.abbreviate_orig("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs");
      String string8 = WordUtils.capitalize(" ", charArray0);
      String string9 = WordUtils.capitalize("javajava.endorsed.dirs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 64, (-2943), "javajava.endorsed.dirs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test304()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test22086()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C");
      char[] charArray0 = new char[2];
      charArray0[0] = '\\';
      charArray0[1] = ',';
      String string3 = WordUtils.uncapitalize("", charArray0);
      String string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
      String string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate(" ", 10, 1326, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20726()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;");
      char[] charArray0 = new char[2];
      charArray0[1] = '\u0000';
      String string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22170()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21401()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test17522()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18561()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.capitalizeFully("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("HN", 32, 1326, "&");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1616()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      String string0 = " +UK";
      String string1 = WordUtils.initials(" +UK", charArray0);
      String string2 = WordUtils.swapCase("PZ0");
      int int0 = (-372);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -372
      WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1178()  throws Throwable  {
    try {
      WordUtils wordUtils0 = new WordUtils();
      String string0 = WordUtils.swapCase("WDz%n$P");
      String string1 = WordUtils.wrap(" ", 679, (String) null, true);
      String string2 = "defects4j.instrumentation.enabled";
      String string3 = WordUtils.capitalize("defects4j.instrumentation.enabled");
      String string4 = ";>uugCwKvh52Pi;h#n";
      char[] charArray0 = new char[9];
      charArray0[0] = 'u';
      charArray0[1] = 'L';
      charArray0[2] = ']';
      charArray0[3] = 'R';
      charArray0[4] = ',';
      charArray0[5] = 'S';
      charArray0[6] = '8';
      charArray0[7] = 'b';
      charArray0[8] = 'L';
      String string5 = WordUtils.initials(";>uugCwKvh52Pi;h#n", charArray0);
      int int0 = 0;
      String string6 = WordUtils.abbreviate(" <", 0, 0, " <");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 98
      WordUtils.abbreviate_orig(" ", 'b', 'L', " <");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = WordUtils.swapCase("file.separator");
      int int0 = 794;
      String string1 = WordUtils.wrap("", 794);
      String string2 = "";
      String string3 = WordUtils.swapCase("");
      String string4 = WordUtils.capitalizeFully("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 144
      WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0);
      String string6 = WordUtils.initials("EptD4#0}

public void test20726()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;");
      char[] charArray0 = new char[2];
      charArray0[1] = '\u0000';
      String string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22170()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21401()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test17522()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22170()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21401()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17522()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("eptD4#0}

public void test18561()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``");
      String string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C");
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.capitalizeFully("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("HN", 32, 1326, "&");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1616()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      String string0 = " +UK";
      String string1 = WordUtils.initials(" +UK", charArray0);
      String string2 = WordUtils.swapCase("PZ0");
      int int0 = (-372);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -372
      WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1178()  throws Throwable  {
    try {
      WordUtils wordUtils0 = new WordUtils();
      String string0 = WordUtils.swapCase("WDz%n$P");
      String string1 = WordUtils.wrap(" ", 679, (String) null, true);
      String string2 = "defects4j.instrumentation.enabled";
      String string3 = WordUtils.capitalize("defects4j.instrumentation.enabled");
      String string4 = ";>uugCwKvh52Pi;h#n";
      char[] charArray0 = new char[9];
      charArray0[0] = 'u';
      charArray0[1] = 'L';
      charArray0[2] = ']';
      charArray0[3] = 'R';
      charArray0[4] = ',';
      charArray0[5] = 'S';
      charArray0[6] = '8';
      charArray0[7] = 'b';
      charArray0[8] = 'L';
      String string5 = WordUtils.initials(";>uugCwKvh52Pi;h#n", charArray0);
      int int0 = 0;
      String string6 = WordUtils.abbreviate(" <", 0, 0, " <");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 98
      WordUtils.abbreviate_orig(" ", 'b', 'L', " <");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test36()  throws Throwable  {
    try {
      String string0 = WordUtils.swapCase("file.separator");
      int int0 = 794;
      String string1 = WordUtils.wrap("", 794);
      String string2 = "";
      String string3 = WordUtils.swapCase("");
      String string4 = WordUtils.capitalizeFully("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 144
      WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0);
      String string3 = WordUtils.swapCase((String) null);
      String string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs");
      String string5 = WordUtils.capitalize("eptD4#0}

public void test24_dup6()  throws Throwable  {
    try {
      char[] charArray0 = new char[5];
      charArray0[0] = 'n';
      charArray0[1] = 'a';
      charArray0[2] = ']';
      charArray0[3] = 'J';
      charArray0[4] = '(';
      String string0 = WordUtils.initials("", charArray0);
      String string1 = WordUtils.initials("4.1", charArray0);
      WordUtils wordUtils0 = new WordUtils();
      String string2 = WordUtils.abbreviate_orig("", 1, 16, " ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '';
      String string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j");
      WordUtils wordUtils0 = new WordUtils();
      String string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils");
      String string2 = WordUtils.initials("eptD4#0}

public void test3_dup6()  throws Throwable  {
    try {
      char[] charArray0 = new char[4];
      charArray0[0] = '+';
      charArray0[1] = '+';
      String string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test304()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23548()  throws Throwable  {
    try {
      String string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j");
      String string1 = WordUtils.initials("");
      String string2 = WordUtils.abbreviate("", 52, 52, "");
      String string3 = WordUtils.initials("");
      String string4 = WordUtils.abbreviate_orig("PX7lIG C25a\"", (-3834), 32, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      WordUtils.abbreviate("d$z^]Oa:i>&Z]-aO", 2221, 32, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}