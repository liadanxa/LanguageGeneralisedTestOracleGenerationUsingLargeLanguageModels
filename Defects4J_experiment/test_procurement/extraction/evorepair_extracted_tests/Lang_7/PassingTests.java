// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.math.BigDecimal;
import java.math.BigInteger;
import org.apache.commons.lang3.math.NumberUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test5006()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      String string0 = "X5!,2.A~e8";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("X5!,2.A~e8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1638()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) (-1);
      byteArray0[1] = (byte) (-22);
      byteArray0[2] = (byte)57;
      byteArray0[3] = (byte) (-64);
      byte byte0 = NumberUtils.min(byteArray0);
      byte byte1 = NumberUtils.max(byteArray0);
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      int[] intArray0 = new int[4];
      intArray0[0] = (int) (byte) (-22);
      intArray0[1] = (int) (byte)57;
      intArray0[2] = (int) (byte) (-22);
      String string1 = "-0X";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber_orig("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1191()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt((String) null);
      int int1 = NumberUtils.max((-181730665), 0, (-181730665));
      boolean boolean0 = NumberUtils.isDigits((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = NumberUtils.toByte("LoToxm> MRaVgM");
      double double0 = NumberUtils.toDouble("LoToxm> MRaVgM", 738.5272805);
      String string0 = "0X";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber_orig("0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12544()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \" is not a valid number.\"
      NumberUtils.createNumber_orig("0X is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4704()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      boolean boolean0 = NumberUtils.isNumber(" vs ");
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber_orig("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1592()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      short[] shortArray0 = new short[7];
      shortArray0[0] = (short)27899;
      shortArray0[1] = (short) (-228);
      shortArray0[2] = (short)1160;
      shortArray0[3] = (short)2004;
      shortArray0[4] = (short)108;
      shortArray0[5] = (short) (-2780);
      shortArray0[6] = (short) (-63);
      short short0 = NumberUtils.min(shortArray0);
      Number number1 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Ah is not a valid number.
      NumberUtils.createNumber_orig("Ah");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20155()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0D");
      short short0 = (short)87;
      short[] shortArray0 = new short[5];
      shortArray0[0] = (short)87;
      shortArray0[1] = (short)87;
      shortArray0[2] = (short)87;
      shortArray0[3] = (short)87;
      shortArray0[4] = (short)87;
      short short1 = NumberUtils.max(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // .}~:6 fk:~M]<Mb Exv is not a valid number.
      NumberUtils.createNumber_orig(".}

public void test23037()  throws Throwable  {
    try {
      String string0 = "0D";
      Number number0 = NumberUtils.createNumber("0D");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1655()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte((String) null);
      long[] longArray0 = new long[2];
      longArray0[0] = (long) (byte)0;
      longArray0[1] = (long) (byte)0;
      long long0 = NumberUtils.min(longArray0);
      float float0 = NumberUtils.toFloat((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      long long1 = NumberUtils.max((-1L), (long) (byte)0, (-1812L));
      byte byte1 = (byte)105;
      byte byte2 = (byte) (-124);
      byte byte3 = NumberUtils.max((byte) (-124), (byte) (-124), (byte)105);
      short[] shortArray0 = new short[2];
      shortArray0[0] = (short) (byte)105;
      shortArray0[1] = (short) (byte)105;
      short short0 = NumberUtils.max(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1102()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte((String) null);
      long[] longArray0 = new long[2];
      longArray0[0] = (long) (byte)0;
      longArray0[1] = (long) (byte)0;
      long long0 = NumberUtils.min(longArray0);
      float float0 = NumberUtils.toFloat((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      long long1 = NumberUtils.max((-1L), (long) (byte)0, (-1812L));
      byte byte1 = NumberUtils.max((byte) (-124), (byte) (-124), (byte)105);
      short[] shortArray0 = new short[2];
      shortArray0[0] = (short) (byte)105;
      shortArray0[1] = (short) (byte)105;
      short short0 = NumberUtils.max(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22404()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber_orig(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19802()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6684()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      float float0 = NumberUtils.min(Float.NaN, (-1895.8F), (-1895.8F));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber_orig("0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test735()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      float float0 = NumberUtils.min(Float.NaN, (-1895.8F), (-1895.8F));
      short short0 = NumberUtils.toShort("");
      double double0 = NumberUtils.max(0.0, (-2841.34769), 2054.9934522891117);
      short[] shortArray0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.max((short[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18307()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".1");
      // Declared exception: java.lang.NumberFormatException
      // COe@8=1; is not a valid number.
      NumberUtils.createNumber_orig("COe@8=1;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17254()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".1");
      // Declared exception: java.lang.NumberFormatException
      // j&lC:ZZXK6+Mp;xget is not a valid number.
      NumberUtils.createNumber_orig("j&lC:ZZXK6+Mp;xget");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23807()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".1");
      // Declared exception: java.lang.NumberFormatException
      // jl&lC:ZZXK6&Mp;xget is not a valid number.
      NumberUtils.createNumber_orig("jl&lC:ZZXK6&Mp;xget");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18209()  throws Throwable  {
    try {
      Float float0 = NumberUtils.FLOAT_ZERO;
      Number number0 = NumberUtils.createNumber(".1");
      // Declared exception: java.lang.NumberFormatException
      // - is not a valid number.
      NumberUtils.createNumber_orig("-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2099()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("i1");
      float[] floatArray0 = new float[4];
      floatArray0[0] = 1.0F;
      double double0 = NumberUtils.max((double) 1.0F, (double) 1.0F, (-2017.1618669297));
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = NumberUtils.toByte("--^,cue>@y[s9`)-x");
      // Declared exception: java.lang.NumberFormatException
      // defects4j.instrumentation.enabled is not a valid number.
      NumberUtils.createNumber_orig("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6832()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = 2257;
      intArray0[1] = (-1255);
      intArray0[2] = 3801;
      intArray0[3] = 100;
      intArray0[4] = 2;
      intArray0[5] = 1767;
      int int0 = NumberUtils.max(intArray0);
      Integer integer0 = new Integer(3801);
      int int1 = NumberUtils.min(3801, (-2758), (-2758));
      int int2 = NumberUtils.max(1767, 3801, 0);
      Number number0 = NumberUtils.createNumber("0x8");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"[Defects4J_BugReport_Violation]\"
      NumberUtils.createInteger("[Defects4J_BugReport_Violation]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13378()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("238");
      int int0 = NumberUtils.max(102, (-2845), 3389);
      // Undeclared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createBigInteger("/-2k&f`e;&1>6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21528()  throws Throwable  {
    try {
      double double0 = NumberUtils.toDouble("-0X}zXOZR-(?");
      int int0 = NumberUtils.toInt("3;)c", (int) (byte)101);
      Number number0 = NumberUtils.createNumber("01");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-}

public void test1511()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.toShort((String) null, (short)3201);
      double double0 = NumberUtils.max(0.0, 619.46, (double) (short)3201);
      short[] shortArray0 = new short[6];
      shortArray0[0] = (short)3201;
      shortArray0[1] = (short)3201;
      shortArray0[2] = (short)3201;
      shortArray0[3] = (short)3201;
      shortArray0[4] = (short)3201;
      shortArray0[5] = (short)48;
      short short1 = NumberUtils.min(shortArray0);
      String string0 = "iU/Dfk2U#O7$C:3gUBO";
      Number number1 = NumberUtils.createNumber((String) null);
      short short2 = NumberUtils.min((short)48, (short)75, (short)2);
      long long0 = NumberUtils.max((-1L), (long) (short)3201, (long) (short)2);
      double double1 = NumberUtils.min((-1894.69074316), 0.0, (-482.02195392408123));
      String string1 = "O>`G?/'qfq?1";
      // Declared exception: java.lang.NumberFormatException
      // iU/Dfk2U#O7$C:3gUBO is not a valid number.
      NumberUtils.createNumber_orig("iU/Dfk2U#O7$C:3gUBO");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1193()  throws Throwable  {
    try {
      int int0 = NumberUtils.max((-966), (-1), (-1));
      BigInteger bigInteger0 = NumberUtils.createBigInteger((String) null);
      short short0 = (short)2726;
      short short1 = NumberUtils.toShort("", (short)2726);
      float[] floatArray0 = new float[6];
      floatArray0[0] = (float) (-1);
      floatArray0[1] = (float) (short)2726;
      floatArray0[2] = (float) (-1);
      floatArray0[3] = (float) (-966);
      floatArray0[4] = 1520.05F;
      floatArray0[5] = 1520.05F;
      float float0 = NumberUtils.min(floatArray0);
      Number number0 = NumberUtils.createNumber("0xdef");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"L~w)m|UN$f)VsK8(wki\"
      NumberUtils.createFloat("L~w)m|UN$f)VsK8(wki");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4073()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("pEn0+");
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = NumberUtils.max((byte)7, (byte)45, (byte) (-107));
      Long long0 = NumberUtils.createLong((String) null);
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal((String) null);
      // Declared exception: java.lang.NumberFormatException
      // pEn0+ is not a valid number.
      NumberUtils.createNumber_orig("pEn0+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12789()  throws Throwable  {
    try {
      String string0 = "-0Xe";
      Number number0 = NumberUtils.createNumber("-0Xe");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("..");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3998()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      Integer integer0 = NumberUtils.createInteger((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Threshold must not be negative is not a valid number.
      NumberUtils.createNumber_orig("Threshold must not be negative");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2875()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("");
      String string0 = "9";
      Number number0 = NumberUtils.createNumber("9");
      Long long0 = NumberUtils.createLong((String) null);
      short[] shortArray0 = new short[7];
      shortArray0[0] = (short)0;
      float float0 = NumberUtils.max((float) (short)0, (-1936.82F), (float) (short)0);
      Integer integer0 = NumberUtils.createInteger((String) null);
      double double0 = NumberUtils.toDouble((String) null);
      byte byte0 = (byte)7;
      byte byte1 = NumberUtils.max((byte) (-47), (byte)7, (byte)9);
      long[] longArray0 = new long[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array cannot be empty.
      NumberUtils.max(longArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test917()  throws Throwable  {
    try {
      String string0 = "-0x";
      int[] intArray0 = new int[5];
      intArray0[0] = (-2742);
      Number number0 = NumberUtils.createNumber((String) null);
      short[] shortArray0 = new short[5];
      shortArray0[0] = (short)2252;
      shortArray0[1] = (short) (-536);
      shortArray0[2] = (short)2252;
      shortArray0[3] = (short)3344;
      shortArray0[4] = (short) (-536);
      short short0 = NumberUtils.min(shortArray0);
      long long0 = NumberUtils.max((-1008L), (long) (short)0, (long) (short)3344);
      // Declared exception: java.lang.NumberFormatException
      // -%77f6K-)nGE? is not a valid number.
      NumberUtils.createNumber_orig("-%77f6K-)nGE?");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21764()  throws Throwable  {
    try {
      String string0 = "0Xef";
      Number number0 = NumberUtils.createNumber("0Xef");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10579()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("3");
      boolean boolean0 = NumberUtils.isDigits("3");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"--0XMinimum abbreviation width is 4\"
      NumberUtils.createFloat("--0XMinimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1293()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      long long0 = NumberUtils.toLong("-0X^BUiM\"+r>AT");
      double double0 = NumberUtils.toDouble("b&,t8JQK5lSp", (-1.0));
      long long1 = NumberUtils.min(0L, 1852L, 1251L);
      long[] longArray0 = new long[7];
      longArray0[0] = (-1L);
      longArray0[1] = 1251L;
      longArray0[2] = 1852L;
      longArray0[3] = 1852L;
      longArray0[4] = 0L;
      longArray0[5] = 0L;
      longArray0[6] = 1251L;
      long long2 = NumberUtils.max(longArray0);
      long long3 = NumberUtils.max((-1835L), (-1443L), 1251L);
      int[] intArray0 = new int[6];
      intArray0[0] = 927;
      intArray0[1] = 794;
      intArray0[2] = (-628);
      intArray0[3] = 0;
      intArray0[4] = 0;
      intArray0[5] = (-1671);
      int int0 = NumberUtils.max(intArray0);
      // Undeclared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createBigDecimal("-0X^BUiM\"+r>AT");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2351()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-vI:2ZDj5\"
      NumberUtils.createNumber_orig("-0xvI:2ZDj5");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4122()  throws Throwable  {
    try {
      Float float0 = NumberUtils.createFloat((String) null);
      Number number0 = NumberUtils.createNumber("4");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.max((long[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21256()  throws Throwable  {
    try {
      String string0 = "-0";
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-0Xg1PGW`7\"
      NumberUtils.createNumber_orig("-0x0Xg1PGW`7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4305()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[0] = 4;
      intArray0[1] = (-360);
      intArray0[2] = (-187);
      intArray0[3] = 100;
      intArray0[4] = 100;
      intArray0[5] = 48;
      intArray0[6] = (-11);
      intArray0[7] = 2335;
      int int0 = NumberUtils.min(intArray0);
      boolean boolean0 = NumberUtils.isDigits("...");
      Number number0 = NumberUtils.createNumber("0x64");
      Byte byte0 = new Byte((byte)16);
      // Undeclared exception: java.lang.NumberFormatException
      // multiple points
      NumberUtils.createFloat("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22236()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("6.");
      // Declared exception: java.lang.NumberFormatException
      // C is not a valid number.
      NumberUtils.createNumber_orig("C");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12726()  throws Throwable  {
    try {
      long[] longArray0 = new long[2];
      longArray0[0] = (-2L);
      Long long0 = new Long((-2L));
      Number number0 = NumberUtils.createNumber("-0");
      short[] shortArray0 = new short[14];
      shortArray0[10] = (short)0;
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-Aborting to protect against StackOverflowError - output of one loop is the input of another\"
      NumberUtils.createNumber_orig("-0xAborting to protect against StackOverflowError - output of one loop is the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3508()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      double double0 = NumberUtils.max((double) 0L, 0.0, (double) (short)0);
      Number number1 = NumberUtils.createNumber_orig((String) null);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test901()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      byte[] byteArray0 = new byte[8];
      byteArray0[0] = (byte)0;
      byteArray0[1] = (byte)0;
      byteArray0[2] = (byte)0;
      byteArray0[3] = (byte)0;
      byteArray0[4] = (byte)0;
      byteArray0[5] = (byte)0;
      byteArray0[6] = (byte)0;
      byteArray0[7] = (byte)0;
      byte byte0 = NumberUtils.min(byteArray0);
      float[] floatArray0 = new float[5];
      floatArray0[0] = (float) (byte)0;
      floatArray0[1] = (float) (byte)0;
      floatArray0[2] = (float) (byte)0;
      floatArray0[3] = (float) (byte)0;
      floatArray0[4] = (float) (byte)0;
      float float0 = NumberUtils.max(floatArray0);
      // Declared exception: java.lang.NumberFormatException
      // ]0a]}xxP[Qz Um is not a valid number.
      NumberUtils.createNumber_orig("]0a]}

public void test4588()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.max((short) (-3904), (short) (-948), (short) (-11736));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber_orig("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25483()  throws Throwable  {
    try {
      String string0 = "78";
      Number number0 = NumberUtils.createNumber("78");
      byte byte0 = NumberUtils.toByte("78");
      long[] longArray0 = new long[13];
      longArray0[0] = (long) (byte)78;
      long long0 = NumberUtils.max(longArray0);
      float float0 = NumberUtils.min((-2822.9453F), (-2822.9453F), (-2822.9453F));
      String string1 = "5Edxgq6`.,Zw";
      // Declared exception: java.lang.NumberFormatException
      // 5Edxgq6`.,Zw is not a valid number.
      NumberUtils.createNumber_orig("5Edxgq6`.,Zw");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16394()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("78");
      int int0 = NumberUtils.toInt("78", (-224));
      // Declared exception: java.lang.NumberFormatException
      // Sign character in wrong position
      NumberUtils.createNumber_orig("0x-0Xdefects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1674()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4893()  throws Throwable  {
    try {
      byte byte0 = (byte)104;
      byte byte1 = NumberUtils.max((byte) (-111), (byte)16, (byte)104);
      short[] shortArray0 = new short[1];
      shortArray0[0] = (short) (byte)104;
      short short0 = NumberUtils.max(shortArray0);
      byte byte2 = NumberUtils.min((byte) (-111), (byte) (-111), (byte)69);
      String string0 = "Threshold must not be negative";
      int int0 = NumberUtils.toInt("Threshold must not be negative", (int) (short)104);
      short short1 = NumberUtils.max(shortArray0);
      double double0 = NumberUtils.toDouble("Threshold must not be negative");
      Number number0 = NumberUtils.createNumber((String) null);
      int int1 = NumberUtils.toInt(".");
      String string1 = "\\i`X";
      // Declared exception: java.lang.NumberFormatException
      // i`X is not a valid number.
      NumberUtils.createNumber_orig("i`X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4389()  throws Throwable  {
    try {
      int int0 = NumberUtils.max((-2016), (-2016), (-1385));
      byte byte0 = NumberUtils.toByte("xMk^p");
      float float0 = NumberUtils.max((float) (-2016), (float) 0, (float) (-1385));
      String string0 = "b)[+C8?2~]s";
      int int1 = NumberUtils.toInt("b)[+C8?2~]s");
      Number number0 = NumberUtils.createNumber((String) null);
      long long0 = NumberUtils.toLong("Array cannot be empty.");
      short[] shortArray0 = new short[7];
      shortArray0[0] = (short) (byte)0;
      shortArray0[1] = (short) (byte)0;
      shortArray0[2] = (short) (byte)0;
      shortArray0[3] = (short) (byte)0;
      shortArray0[4] = (short) (byte)0;
      shortArray0[5] = (short) (byte)0;
      shortArray0[6] = (short) (byte)0;
      short short0 = NumberUtils.min(shortArray0);
      Number number1 = NumberUtils.createNumber_orig("-0");
      short short1 = NumberUtils.min(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"Array cannot be empty.\"
      NumberUtils.createNumber_orig("0XArray cannot be empty.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1794()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = 108;
      Number number0 = NumberUtils.createNumber_orig("0x1");
      int int0 = NumberUtils.toInt("0x1", 108);
      int int1 = NumberUtils.toInt("0x1", 108);
      byte byte0 = NumberUtils.toByte((String) null);
      Number number1 = NumberUtils.createNumber_orig("0x1");
      int int2 = NumberUtils.toInt("0x1", 108);
      short short0 = NumberUtils.max((short) (-203), (short)101, (short)1027);
      Number number2 = NumberUtils.createNumber_orig((String) null);
      Long long0 = NumberUtils.createLong((String) null);
      Number number3 = NumberUtils.createNumber((String) null);
      double double0 = NumberUtils.max((double) 108, 2673.1296693076897, (double) 108);
      short short1 = NumberUtils.max((short)950, (short)1027, (short) (byte)0);
      String string0 = "";
      long long1 = NumberUtils.toLong("");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"X,\"
      NumberUtils.createBigInteger("-0X,");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5893()  throws Throwable  {
    try {
      long[] longArray0 = new long[1];
      longArray0[0] = 1L;
      long long0 = NumberUtils.min(longArray0);
      byte byte0 = NumberUtils.max((byte) (-110), (byte) (-110), (byte)88);
      Byte byte1 = new Byte((byte) (-110));
      long long1 = NumberUtils.toLong("Po");
      Number number0 = NumberUtils.createNumber("-0xdef");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("b<55eK|Ip7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16804()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber_orig("18");
      Number number1 = NumberUtils.createNumber("18");
      long[] longArray0 = new long[6];
      longArray0[0] = (-1L);
      longArray0[1] = 1699L;
      longArray0[2] = 220L;
      longArray0[3] = 261L;
      longArray0[4] = 64L;
      longArray0[5] = 333L;
      long long0 = NumberUtils.max(longArray0);
      byte byte0 = NumberUtils.toByte("+wRbH", (byte)70);
      float float0 = NumberUtils.max(1.0F, (-427.82F), 5866.415F);
      byte[] byteArray0 = new byte[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array cannot be empty.
      NumberUtils.min(byteArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4296()  throws Throwable  {
    try {
      String string0 = "-0xdef";
      Number number0 = NumberUtils.createNumber("-0xdef");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.min((float[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15084()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - output of one loop is .he input of another is not a valid number.
      NumberUtils.createNumber_orig("Aborting to protect against StackOverflowError - output of one loop is .he input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14986()  throws Throwable  {
    try {
      String string0 = "-0";
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17203()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("1.");
      boolean boolean0 = NumberUtils.isDigits("C\"");
      // Declared exception: java.lang.NumberFormatException
      // - is not a valid number.
      NumberUtils.createNumber_orig("-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8674()  throws Throwable  {
    try {
      float[] floatArray0 = new float[3];
      floatArray0[0] = 0.0F;
      floatArray0[1] = (-2705.8867F);
      double double0 = NumberUtils.max((double) (-2705.8867F), (double) (-2705.8867F), 0.0);
      Number number0 = NumberUtils.createNumber("1.");
      String string0 = "Minimum abbreviation width is 4";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6117()  throws Throwable  {
    try {
      float[] floatArray0 = new float[3];
      floatArray0[0] = 0.0F;
      floatArray0[1] = (-2705.8867F);
      floatArray0[2] = (-2705.8867F);
      byte byte0 = NumberUtils.min((byte)16, (byte)16, (byte)16);
      int int0 = NumberUtils.toInt("The Array must not be null");
      double double0 = NumberUtils.max(462.600820607, 462.600820607, (double) (byte)16);
      Number number0 = NumberUtils.createNumber("1.");
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber_orig("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test738()  throws Throwable  {
    try {
      Integer integer0 = NumberUtils.createInteger((String) null);
      int int0 = NumberUtils.toInt("");
      short short0 = NumberUtils.toShort("", (short)120);
      boolean boolean0 = NumberUtils.isDigits("");
      Number number0 = NumberUtils.createNumber((String) null);
      byte[] byteArray0 = new byte[6];
      byteArray0[0] = (byte)0;
      byteArray0[1] = (byte) (-45);
      byteArray0[2] = (byte)0;
      byteArray0[3] = (byte)0;
      byteArray0[4] = (byte)0;
      byteArray0[5] = (byte)27;
      byte byte0 = NumberUtils.min(byteArray0);
      short short1 = NumberUtils.toShort("Aborting to protect against StackOverflowError - output of one loop is the input of another", (short) (byte)0);
      int int1 = 0;
      int int2 = NumberUtils.max((-1205), 1014, 1838);
      // Declared exception: java.lang.NumberFormatException
      // 2qMF/BE@)* is not a valid number.
      NumberUtils.createNumber_orig("2qMF/BE@)*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test467()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      boolean boolean0 = NumberUtils.isDigits((String) null);
      short short0 = NumberUtils.max((short)65, (short) (-1290), (short) (-307));
      NumberUtils numberUtils0 = new NumberUtils();
      float[] floatArray0 = new float[6];
      floatArray0[0] = (float) (long)numberUtils0.LONG_ZERO;
      floatArray0[1] = (float) (short)numberUtils0.SHORT_ONE;
      floatArray0[2] = (float) (int)numberUtils0.INTEGER_ZERO;
      floatArray0[3] = (float) numberUtils0.FLOAT_MINUS_ONE;
      floatArray0[4] = (float) (int)numberUtils0.INTEGER_MINUS_ONE;
      double[] doubleArray0 = new double[2];
      floatArray0[4] = (float) (byte)numberUtils0.BYTE_MINUS_ONE;
      doubleArray0[1] = (double) (byte)numberUtils0.BYTE_ZERO;
      double double0 = NumberUtils.max((-1241.0), (double) 0.0F, 807.185);
      // Declared exception: java.lang.NumberFormatException
      // K%]& is not a valid number.
      NumberUtils.createNumber_orig("K%]&");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20842()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0f");
      // Declared exception: java.lang.NumberFormatException
      // (.^\"A3f~=<=S0n/6_3W is not a valid number.
      NumberUtils.createNumber_orig("(.^\"A3f~=<=S0n/6_3W");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4483()  throws Throwable  {
    try {
      String string0 = ".eqL_./";
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // .eqL_./ is not a valid number.
      NumberUtils.createNumber_orig(".eqL_./");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2739()  throws Throwable  {
    try {
      short short0 = (short)411;
      short short1 = NumberUtils.min((short)411, (short) (-184), (short)411);
      String string0 = "7";
      Number number0 = NumberUtils.createNumber("7");
      double double0 = NumberUtils.toDouble("7");
      Double double1 = new Double((short) (-184));
      // Declared exception: java.lang.NumberFormatException
      // [Defects4J_BugReport_Violation] is not a valid number.
      NumberUtils.createNumber_orig("[Defects4J_BugReport_Violation]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1893()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber_orig((String) null);
      int int0 = NumberUtils.toInt("Gk$)]or ?8ys4");
      Number number1 = NumberUtils.createNumber((String) null);
      double double0 = NumberUtils.toDouble("Gk$)]or ?8ys4");
      byte byte0 = (byte)0;
      short short0 = NumberUtils.toShort("p{InCombiningDiacriticalMarks}+");
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber_orig(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26()  throws Throwable  {
    try {
      long[] longArray0 = new long[3];
      longArray0[0] = 2773L;
      longArray0[1] = 256L;
      longArray0[2] = 1L;
      long long0 = NumberUtils.min(longArray0);
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal((String) null);
      float float0 = NumberUtils.min(0.0F, (float) 1L, (-2568.52F));
      long long1 = NumberUtils.max(longArray0);
      double double0 = NumberUtils.max(1.0, (double) 2773L, 2170.0);
      float float1 = NumberUtils.min(0.0F, (-2568.52F), (float) 2773L);
      short short0 = NumberUtils.min((short) (-515), (short)2, (short) (-515));
      Number number0 = NumberUtils.createNumber((String) null);
      NumberUtils numberUtils0 = new NumberUtils();
      Number number1 = NumberUtils.createNumber((String) null);
      int int0 = NumberUtils.min((int) (short) (-515), (-2198), (-5518));
      // Declared exception: java.lang.NumberFormatException
      // maDMg=A is not a valid number.
      NumberUtils.createNumber_orig("maDMg=A");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18937()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // R9+;GD29=Co,W@lE~Q is not a valid number.
      NumberUtils.createNumber_orig("R9+;GD29=Co,W@lE~Q");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17383()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21782()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber_orig("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23231()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // B.!i)'DEN0W is not a valid number.
      NumberUtils.createNumber_orig("B.!i)'DEN0W");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11972()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // /]e>k&;}>!xJE is not a valid number.
      NumberUtils.createNumber_orig("/]e>k&;}

public void test2848()  throws Throwable  {
    try {
      int int0 = NumberUtils.max((-2654), 1312, 1312);
      short short0 = NumberUtils.max((short)70, (short)70, (short)16);
      byte byte0 = NumberUtils.toByte("l+vba#W.Pl", (byte)31);
      Number number0 = NumberUtils.createNumber((String) null);
      short short1 = NumberUtils.min((short) (byte)31, (short) (-3259), (short) (-3259));
      byte byte1 = NumberUtils.toByte("l+vba#W.Pl");
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) (byte)31;
      // Declared exception: java.lang.NumberFormatException
      // l+vba#W.Pl is not a valid number.
      NumberUtils.createNumber_orig("l+vba#W.Pl");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18635()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".0");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \".0\"
      NumberUtils.createLong(".0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5836()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      String string0 = "..";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("..");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21040()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // dW;IJbw?Ez` zk is not a valid number.
      NumberUtils.createNumber_orig("dW;IJbw?Ez` zk");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7964()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("N]UB{j|F");
      Number number0 = NumberUtils.createNumber("0Xef");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"-0Xef\"
      NumberUtils.createDouble("-0Xef");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6762()  throws Throwable  {
    try {
      String string0 = "-0xe# [f6GjoyWZ8HI}zel";
      boolean boolean0 = NumberUtils.isNumber("-0xe# [f6GjoyWZ8HI}zel");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-e# [f6GjoyWZ8HI}

public void test5903()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("3");
      int int0 = (-1);
      // Declared exception: java.lang.NumberFormatException
      // zU\u0001uZF is not a valid number.
      NumberUtils.createNumber_orig("zU\u0001uZF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5691()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("3");
      short short0 = (short) (-28112);
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal("3");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.math.NumberUtils is not a valid number.
      NumberUtils.createNumber_orig("org.apache.commons.lang3.math.NumberUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3000()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[3];
      byteArray0[1] = (byte) (-30);
      byteArray0[2] = (byte) (-90);
      boolean boolean0 = NumberUtils.isDigits((String) null);
      short short0 = NumberUtils.toShort((String) null);
      boolean boolean1 = NumberUtils.isNumber("|)F.");
      Number number0 = NumberUtils.createNumber("-0X3");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.min((int[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2927()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("3");
      Number number1 = NumberUtils.createNumber_orig("2d");
      short short0 = (short)666;
      short short1 = NumberUtils.max((short)666, (short) (-4696), (short)8);
      int[] intArray0 = new int[5];
      intArray0[0] = (int) (short) (-4696);
      intArray0[1] = (int) (short)666;
      intArray0[2] = (int) (short)8192;
      intArray0[3] = (int) (short)8192;
      intArray0[4] = (int) (short) (-4696);
      int int0 = NumberUtils.max(intArray0);
      float[] floatArray0 = new float[6];
      floatArray0[0] = (float) 8192;
      floatArray0[1] = (float) (-4696);
      floatArray0[2] = (float) 68;
      floatArray0[3] = (float) (-4696);
      floatArray0[4] = Float.NaN;
      floatArray0[5] = (float) (-4696);
      float float0 = NumberUtils.max(floatArray0);
      long long0 = NumberUtils.toLong("2d", (-122L));
      NumberUtils numberUtils0 = new NumberUtils();
      byte[] byteArray0 = new byte[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array cannot be empty.
      NumberUtils.max(byteArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test697()  throws Throwable  {
    try {
      String string0 = "5";
      Number number0 = NumberUtils.createNumber("5");
      short short0 = NumberUtils.toShort("5");
      String string1 = null;
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.max((long[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1703()  throws Throwable  {
    try {
      short[] shortArray0 = new short[4];
      shortArray0[0] = (short)0;
      shortArray0[1] = (short) (-1305);
      Number number0 = NumberUtils.createNumber("9");
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = (double) (short)0;
      doubleArray0[1] = (-534.0);
      doubleArray0[2] = (double) (short) (-1305);
      doubleArray0[3] = (double) (short)0;
      doubleArray0[4] = (double) (short) (-1305);
      double double0 = NumberUtils.max(doubleArray0);
      // Undeclared exception: java.lang.NumberFormatException
      // Zero length BigInteger
      NumberUtils.createBigInteger("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1201()  throws Throwable  {
    try {
      short short0 = NumberUtils.min((short)377, (short)2708, (short)377);
      int int0 = NumberUtils.toInt("~X&GZ= $^pe3^nQ'(");
      boolean boolean0 = NumberUtils.isNumber("~X&GZ= $^pe3^nQ'(");
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // ~X&GZ= $^pe3^nQ'( is not a valid number.
      NumberUtils.createNumber_orig("~X&GZ= $^pe3^nQ'(");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1868()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[1];
      byteArray0[0] = (byte) (-1);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber_orig("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16412()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte((String) null);
      Number number0 = NumberUtils.createNumber("-0xd3");
      String string0 = "8T1EH2acML?Ziz";
      // Declared exception: java.lang.NumberFormatException
      // 8T1EH2acML?Ziz is not a valid number.
      NumberUtils.createNumber_orig("8T1EH2acML?Ziz");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8314()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(2998, 2998, 2998);
      NumberUtils numberUtils0 = new NumberUtils();
      Short short0 = new Short((short) numberUtils0.BYTE_ZERO);
      short short1 = NumberUtils.min((short) (-1214), (short) (-5285), (short)69);
      byte byte0 = NumberUtils.toByte((String) null);
      Number number0 = NumberUtils.createNumber("-0xd3");
      // Declared exception: java.lang.NumberFormatException
      // 8T1EH2acML?Ziz is not a valid number.
      NumberUtils.createNumber_orig("8T1EH2acML?Ziz");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1718()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("-0X");
      byte byte0 = NumberUtils.toByte("-0X");
      Number number0 = NumberUtils.createNumber((String) null);
      Long long0 = NumberUtils.LONG_MINUS_ONE;
      short short0 = NumberUtils.max((short) (byte)0, (short)70, (short) (byte)0);
      int int0 = NumberUtils.toInt("");
      // Declared exception: java.lang.NumberFormatException
      // /FY!FL8%153J@ is not a valid number.
      NumberUtils.createNumber_orig("/FY!FL8%153J@");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13458()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0xe");
      // Declared exception: java.lang.NumberFormatException
      // Pf is not a valid number.
      NumberUtils.createNumber_orig("Pf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20051()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0xe");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber_orig("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22092()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0xe");
      Number number1 = NumberUtils.createNumber_orig((String) null);
      boolean boolean0 = NumberUtils.isDigits("eP");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22120()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0D");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber_orig("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4656()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt("^?fu-_p>:A");
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber_orig("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      String string0 = "A blank string is not a valid number";
      float float0 = NumberUtils.toFloat("A blank string is not a valid number");
      short[] shortArray0 = new short[3];
      String string1 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      shortArray0[0] = (short) numberUtils0.SHORT_ZERO;
      shortArray0[1] = (short) (byte)numberUtils0.BYTE_MINUS_ONE;
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) numberUtils0.BYTE_ZERO;
      byteArray0[1] = (byte) numberUtils0.BYTE_MINUS_ONE;
      byteArray0[2] = (byte) numberUtils0.BYTE_ZERO;
      byteArray0[3] = (byte)39;
      byte byte0 = NumberUtils.max(byteArray0);
      shortArray0[2] = (short) numberUtils0.SHORT_ZERO;
      short short0 = NumberUtils.min(shortArray0);
      double double0 = NumberUtils.max((-1473.240792345127), 182.06405037, (double) numberUtils0.BYTE_ONE);
      boolean boolean0 = NumberUtils.isDigits("A blank string is not a valid number");
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number is not a valid number.
      NumberUtils.createNumber_orig("A blank string is not a valid number");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17452()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".3");
      // Declared exception: java.lang.NumberFormatException
      // _xHD# gTl is not a valid number.
      NumberUtils.createNumber_orig("_xHD# gTl");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3512()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber(".3");
      short[] shortArray0 = new short[3];
      shortArray0[0] = (short) (-2358);
      short short0 = (short)14;
      shortArray0[1] = (short)14;
      shortArray0[2] = (short)1610;
      short short1 = NumberUtils.min(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"0X\"
      NumberUtils.createNumber_orig("0X0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1681()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      Number number0 = NumberUtils.createNumber(".3");
      // Undeclared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createBigDecimal("-- vs ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21819()  throws Throwable  {
    try {
      Integer integer0 = NumberUtils.INTEGER_ONE;
      String string0 = "i`eG[gPi'aJdf>XMwf";
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // i`eG[gPi'aJdf>XMwf is not a valid number.
      NumberUtils.createNumber_orig("i`eG[gPi'aJdf>XMwf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8876()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
      NumberUtils.createNumber_orig("Aborting to protect against StackOverflowError - output of one loop is the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14064()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - otput of ne loop i the input of another is not a valid number.
      NumberUtils.createNumber_orig("Aborting to protect against StackOverflowError - otput of ne loop i the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6692()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      double double0 = NumberUtils.toDouble("-0XThe rray must not be null", 2550.138);
      Number number1 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // EmH F is not a valid number.
      NumberUtils.createNumber_orig("EmH F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4813()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3845()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      Number number0 = NumberUtils.createNumber("4");
      float float0 = NumberUtils.min(2903.0F, (float) numberUtils0.INTEGER_ONE, (-2352.2722F));
      Long long0 = NumberUtils.LONG_ZERO;
      boolean boolean0 = NumberUtils.isNumber("0x--SVx3{<}$aScX$nNqA[l");
      short short0 = NumberUtils.toShort("", (short) numberUtils0.SHORT_ONE);
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"C-QtOqup\"
      NumberUtils.createFloat("C-QtOqup");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15093()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("1");
      Byte byte0 = new Byte((byte) (-11));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-)g_pzU\"E.Y( hfDei1W\"
      NumberUtils.createNumber_orig("-0x)g_pzU\"E.Y( hfDei1W");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14296()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte("ef", (byte) (-11));
      Number number0 = NumberUtils.createNumber("1");
      byte byte1 = NumberUtils.toByte("1", (byte) (-11));
      String string0 = null;
      short short0 = new Byte((byte) (-11));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"defects4j.instrumentation.enabled\"
      NumberUtils.createNumber_orig("0xdefects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}