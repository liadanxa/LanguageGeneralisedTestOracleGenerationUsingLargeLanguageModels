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

public class FailingTests {

public void test15858()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // MsJ7UnCiHF8\":.EnR is not a valid number.
      NumberUtils.createNumber("MsJ7UnCiHF8\":.EnR");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15744()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -0KXNFD is not a valid number.
      NumberUtils.createNumber("-0KXNFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15707()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // /?,K\u0007I`hKeG is not a valid number.
      NumberUtils.createNumber("/?,K\u0007I`hKeG");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15334()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("-0X\"scObf_@reJz;GQy))0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15706()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("0X.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13867()  throws Throwable  {
    try {
      String string0 = "G31pw_^/z\"E}67";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("G31pw_^/z\"E}

public void test14544()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // sun.text.Normalizer is not available is not a valid number.
      NumberUtils.createNumber("sun.text.Normalizer is not available");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15404()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -0XThreshold must not be negative is not a valid number.
      NumberUtils.createNumber("-0XThreshold must not be negative");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15053()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // #0U|D?_%.y>-J*'$ is not a valid number.
      NumberUtils.createNumber("#0U|D?_%.y>-J*'$");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13489()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // .*~%on)4e is not a valid number.
      NumberUtils.createNumber(".*~%on)4e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15293()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // hRd4.F0v<&H;]3YF is not a valid number.
      NumberUtils.createNumber("hRd4.F0v<&H;]3YF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13704()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("^J");
      String string0 = "0X^Jz:/\"uj 0f,F";
      // Declared exception: java.lang.NumberFormatException
      // 0X^Jz:/\"uj 0f,F is not a valid number.
      NumberUtils.createNumber("0X^Jz:/\"uj 0f,F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12260()  throws Throwable  {
    try {
      Float float0 = NumberUtils.FLOAT_ZERO;
      Float float1 = NumberUtils.FLOAT_MINUS_ONE;
      float float2 = NumberUtils.toFloat(".FbcKo9bj3.upbHT");
      // Declared exception: java.lang.NumberFormatException
      // CEDN is not a valid number.
      NumberUtils.createNumber("CEDN");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13729()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("-0XINlZ}3j<2");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"X\"
      NumberUtils.createNumber("-0XINlZ}

public void test13626()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // ?y3l is not a valid number.
      NumberUtils.createNumber("?y3l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13588()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("0d.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15641()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("d.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12843()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("-0X\"scObf_@reez;GQy))0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14821()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // E*i) is not a valid number.
      NumberUtils.createNumber("E*i)");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15874()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // mt6AGr( is not a valid number.
      NumberUtils.createNumber("mt6AGr(");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13153()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber_original((String) null);
      int int0 = NumberUtils.min(1896, 1739, 2139);
      Long long0 = NumberUtils.createLong((String) null);
      long long1 = NumberUtils.max((long) 2139, (long) 1896, (long) 1739);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13916()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // SecurityException occurred is not a valid number.
      NumberUtils.createNumber("SecurityException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15914()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("-0X\"scOxf_@reJz;GQy))0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15682()  throws Throwable  {
    try {
      String string0 = "+-0XNFD";
      // Declared exception: java.lang.NumberFormatException
      // +-0XNFD is not a valid number.
      NumberUtils.createNumber("+-0XNFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15815()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("2Jrg4`[d'96Sk2-e0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14387()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -0XNFD is not a valid number.
      NumberUtils.createNumber("-0XNFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9115()  throws Throwable  {
    try {
      Short short0 = new Short((short) (-33));
      // Declared exception: java.lang.NumberFormatException
      // 3=ul is not a valid number.
      NumberUtils.createNumber("3=ul");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11173()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // normal`ze is not a valid number.
      NumberUtils.createNumber("normal`ze");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14557()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // )tw=$'F!0e!JTo is not a valid number.
      NumberUtils.createNumber(")tw=$'F!0e!JTo");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9901()  throws Throwable  {
    try {
      Float float0 = NumberUtils.FLOAT_ZERO;
      Float float1 = NumberUtils.FLOAT_ONE;
      double double0 = NumberUtils.toDouble("-0XStrings mus not be null", (-4221.499145));
      Short short0 = new Short((short) (-1));
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4606()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte("NFD", (byte)34);
      float float0 = NumberUtils.toFloat("--taUy5CiHDZ$");
      // Declared exception: java.lang.NumberFormatException
      // NFD is not a valid number.
      NumberUtils.createNumber("NFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3841()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt(" is not a valid number.", 65);
      Number number0 = NumberUtils.createNumber_original((String) null);
      byte byte0 = (byte)108;
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)108;
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3631()  throws Throwable  {
    try {
      String string0 = "6-Xl";
      // Declared exception: java.lang.NumberFormatException
      // 6-Xl is not a valid number.
      NumberUtils.createNumber("6-Xl");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3160()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt(" is not a valid number.", 65);
      Number number0 = NumberUtils.createNumber_original((String) null);
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)108;
      byte byte0 = (byte) (-8);
      byteArray0[1] = (byte) (-8);
      byteArray0[2] = (byte)108;
      byteArray0[3] = (byte)108;
      byte byte1 = NumberUtils.min(byteArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"INlZ}3j<2\"
      NumberUtils.createNumber("INlZ}

public void test3114()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte("p{InCombiningDiacriticalMarks}+", (byte)1);
      byte byte1 = NumberUtils.toByte("u]", (byte)1);
      double[] doubleArray0 = new double[2];
      doubleArray0[0] = (double) (byte)2;
      doubleArray0[1] = (double) (byte)1;
      double double0 = NumberUtils.min(doubleArray0);
      float float0 = NumberUtils.max(1.0F, (-1.9659724F), Float.NaN);
      float float1 = NumberUtils.toFloat("u]");
      int int0 = NumberUtils.toInt("The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
      int int1 = NumberUtils.toInt((String) null, 70);
      int int2 = NumberUtils.toInt("(txv");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-normalize\"
      NumberUtils.createNumber("-0xnormalize");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2706()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8671()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"y3\"
      NumberUtils.createNumber("y3");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1476()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte("java.text.Normalizer is not available", (byte)100);
      byte byte1 = NumberUtils.min((byte)46, (byte)46, (byte)100);
      double[] doubleArray0 = new double[1];
      double double0 = NumberUtils.min(doubleArray0);
      float float0 = NumberUtils.max(2840.0F, 0.0F, (-1.0F));
      float float1 = NumberUtils.toFloat("u]");
      int int0 = NumberUtils.toInt("java.text.Normalizer is not available");
      int int1 = NumberUtils.toInt("u]", (-916));
      int int2 = NumberUtils.toInt("-0xnormalize");
      // Declared exception: java.lang.NumberFormatException
      // 0-(0<(N[4.>mhSnqr~ is not a valid number.
      NumberUtils.createNumber("0-(0<(N[4.>mhSnqr~");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1340()  throws Throwable  {
    try {
      String string0 = "";
      boolean boolean0 = NumberUtils.isDigits("");
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (-1930.25617);
      doubleArray0[1] = (-113.0);
      doubleArray0[2] = (-1836.9405);
      doubleArray0[3] = (-3005.4255);
      double double0 = NumberUtils.min(doubleArray0);
      String string1 = "L-eNa6A5$==acp";
      // Declared exception: java.lang.NumberFormatException
      // 0X is not a valid number. is not a valid number.
      NumberUtils.createNumber("0X is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7406()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-s+\"
      NumberUtils.createNumber("-0xs+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test866()  throws Throwable  {
    try {
      long long0 = NumberUtils.min((-472L), 5931L, (-12L));
      // Declared exception: java.lang.NumberFormatException
      // normalize is not a valid number.
      NumberUtils.createNumber("normalize");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test678()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("");
      byte byte0 = NumberUtils.toByte("H,?c{#4U9+*!~X|,AW");
      int[] intArray0 = new int[3];
      intArray0[0] = (int) (byte)0;
      intArray0[1] = (-867);
      intArray0[2] = (int) (byte)0;
      int int0 = NumberUtils.max(intArray0);
      long long0 = NumberUtils.max((long) 0, 0L, 1947L);
      long long1 = NumberUtils.min(0L, 1L, (-1L));
      double double0 = NumberUtils.toDouble("");
      float[] floatArray0 = new float[2];
      floatArray0[0] = (float) 1L;
      floatArray0[1] = (float) 0;
      float float0 = NumberUtils.max(floatArray0);
      long[] longArray0 = new long[4];
      longArray0[0] = (-1L);
      longArray0[1] = 0L;
      longArray0[3] = 1947L;
      long long2 = NumberUtils.max(longArray0);
      // Declared exception: java.lang.NumberFormatException
      // ^Jz:/\"uj 0f,F is not a valid number.
      NumberUtils.createNumber_original("^Jz:/\"uj 0f,F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test548()  throws Throwable  {
    try {
      int int0 = 65;
      int int1 = NumberUtils.toInt(") Im][Yw", 65);
      String string0 = null;
      Number number0 = NumberUtils.createNumber_original((String) null);
      int int2 = NumberUtils.min(65, 65, 2);
      long long0 = NumberUtils.max((-897L), (-897L), (long) 65);
      byte byte0 = (byte)108;
      byte[] byteArray0 = new byte[8];
      byteArray0[0] = (byte)108;
      byteArray0[1] = (byte)108;
      byteArray0[2] = (byte)108;
      byteArray0[3] = (byte)108;
      byteArray0[4] = (byte)108;
      byteArray0[5] = (byte)108;
      byteArray0[6] = (byte)108;
      byteArray0[7] = (byte)108;
      byte byte1 = NumberUtils.min(byteArray0);
      int int3 = NumberUtils.toInt((String) null, (int) (byte)108);
      String string1 = "sun.text.Normalizer is not available";
      // Declared exception: java.lang.NumberFormatException
      // sun.text.Normalizer is not available is not a valid number.
      NumberUtils.createNumber_original("sun.text.Normalizer is not available");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test461()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("kP*1");
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test379()  throws Throwable  {
    try {
      String string0 = "taUy5CiHDZ$";
      float float0 = (-1510.6239F);
      float float1 = NumberUtils.toFloat("taUy5CiHDZ$", (-1510.6239F));
      double double0 = NumberUtils.toDouble("taUy5CiHDZ$");
      boolean boolean0 = NumberUtils.isDigits("taUy5CiHDZ$");
      double[] doubleArray0 = new double[8];
      byte byte0 = NumberUtils.toByte("#%1-^j)-1S<", (byte)115);
      double double1 = NumberUtils.min(doubleArray0);
      // Declared exception: java.lang.NumberFormatException
      // -;T~XhF is not a valid number.
      NumberUtils.createNumber("-;T~XhF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test364()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt(") Im][Yw", 65);
      Number number0 = NumberUtils.createNumber_original((String) null);
      boolean boolean0 = NumberUtils.isDigits(") Im][Yw");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.min((double[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test80()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt(") Im][Yw", 65);
      Number number0 = NumberUtils.createNumber_original((String) null);
      int int1 = NumberUtils.min((-1985), 16, 2);
      int int2 = NumberUtils.toInt("QdhgH1O;P3`o\ff97");
      short[] shortArray0 = new short[4];
      shortArray0[0] = (short)32;
      shortArray0[1] = (short)2643;
      shortArray0[2] = (short) (-33);
      shortArray0[3] = (short)0;
      short short0 = NumberUtils.max(shortArray0);
      short short1 = NumberUtils.max((short)32, (short)101, (short)32);
      double double0 = NumberUtils.max((double) (short)0, (double) (short)32, (double) 2);
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"_2p/ce)W):rEWyJ^/F\"
      NumberUtils.createLong("_2p/ce)W):rEWyJ^/F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test76()  throws Throwable  {
    try {
      String string0 = "Minimum abbreviation width is 4";
      byte byte0 = (byte)0;
      byte byte1 = NumberUtils.toByte("Minimum abbreviation width is 4", (byte)0);
      double double0 = NumberUtils.max(555.0, (double) (byte)0, (double) (byte)0);
      int[] intArray0 = new int[5];
      intArray0[0] = (int) (byte)0;
      intArray0[1] = (int) (byte)0;
      intArray0[2] = (int) (byte)0;
      intArray0[3] = (int) (byte)0;
      intArray0[4] = (int) (byte)0;
      int int0 = NumberUtils.max(intArray0);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8628()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test54()  throws Throwable  {
    try {
      String string0 = "^Jz:/\"uj 0f,F";
      long long0 = NumberUtils.toLong("^Jz:/\"uj 0f,F");
      double double0 = NumberUtils.min((double) 0L, (double) 0L, 1.0);
      long long1 = 438L;
      long long2 = NumberUtils.max(438L, 438L, 438L);
      short short0 = NumberUtils.min((short)527, (short)527, (short)2375);
      float float0 = NumberUtils.max((float) 438L, (float) (short)527, (float) (short)527);
      boolean boolean0 = NumberUtils.isNumber("");
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // ^Jz:/\"uj 0f,F is not a valid number.
      NumberUtils.createNumber_original("^Jz:/\"uj 0f,F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11732()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // <-^Jz:/\"uj 0f,F is not a valid number.
      NumberUtils.createNumber("<-^Jz:/\"uj 0f,F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test38()  throws Throwable  {
    try {
      int int0 = 101;
      int int1 = 0;
      int int2 = 571;
      int int3 = NumberUtils.max(101, 0, 571);
      Float float0 = NumberUtils.createFloat((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Strings must not be null is not a valid number.
      NumberUtils.createNumber_original("Strings must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat(" is not a valid number.");
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22()  throws Throwable  {
    try {
      byte byte0 = (byte) (-113);
      byte byte1 = NumberUtils.max((byte) (-1), (byte) (-113), (byte) (-113));
      // Declared exception: java.lang.NumberFormatException
      // vX-M is not a valid number.
      NumberUtils.createNumber_original("vX-M");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^");
      boolean boolean1 = NumberUtils.isNumber("!8wSV=(GLMW^");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"The Array must not be null\"
      NumberUtils.createLong("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      String string0 = "";
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3523()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      //  vs  is not a valid number.
      NumberUtils.createNumber(" vs ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test461()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("kP*1");
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test379()  throws Throwable  {
    try {
      String string0 = "taUy5CiHDZ$";
      float float0 = (-1510.6239F);
      float float1 = NumberUtils.toFloat("taUy5CiHDZ$", (-1510.6239F));
      double double0 = NumberUtils.toDouble("taUy5CiHDZ$");
      boolean boolean0 = NumberUtils.isDigits("taUy5CiHDZ$");
      double[] doubleArray0 = new double[8];
      byte byte0 = NumberUtils.toByte("#%1-^j)-1S<", (byte)115);
      double double1 = NumberUtils.min(doubleArray0);
      // Declared exception: java.lang.NumberFormatException
      // -;T~XhF is not a valid number.
      NumberUtils.createNumber("-;T~XhF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11732()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // <-^Jz:/\"uj 0f,F is not a valid number.
      NumberUtils.createNumber("<-^Jz:/\"uj 0f,F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat(" is not a valid number.");
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      String string0 = "";
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3523()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      //  vs  is not a valid number.
      NumberUtils.createNumber(" vs ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15753()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15467()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      // Declared exception: java.lang.NumberFormatException
      // -0XENt$ is not a valid number.
      NumberUtils.createNumber("-0XENt$");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15858_dup1()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // java.text.Normalizer is not a valid number.
      NumberUtils.createNumber("java.text.Normalizer");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15101()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Y%D.3**asV;D>^Kj!z> is not a valid number.
      NumberUtils.createNumber("Y%D.3**asV;D>^Kj!z>");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13134()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // IllegalAccessExceptQon occurred is not a valid number.
      NumberUtils.createNumber("IllegalAccessExceptQon occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15614()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // }pfE is not a valid number.
      NumberUtils.createNumber("}

public void test14404()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // l~n=w}7JF is not a valid number.
      NumberUtils.createNumber("l~n=w}

public void test15407()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Kf is not a valid number.
      NumberUtils.createNumber("Kf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14171()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // e]k is not a valid number.
      NumberUtils.createNumber("e]k");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15530()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // #.T9<k is not a valid number.
      NumberUtils.createNumber("#.T9<k");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15580()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"Uzk9\"
      NumberUtils.createNumber("Uzk9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13410()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // D is not a valid number.
      NumberUtils.createNumber("D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13114()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("0_Z<9f8ec;RDxVq7W7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15934()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // A blank string is not a valid number
      NumberUtils.createNumber("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12799()  throws Throwable  {
    try {
      String string0 = "QZS.m^s]z]B-dH2";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("QZS.m^s]z]B-dH2");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13639()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("*R~g%a.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15919()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // ]AU is not a valid number.
      NumberUtils.createNumber("]AU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15576()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbre%iation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15805()  throws Throwable  {
    try {
      Byte byte0 = new Byte((byte)34);
      NumberUtils numberUtils0 = new NumberUtils();
      String string0 = "ENt$";
      // Declared exception: java.lang.NumberFormatException
      // ENt$ is not a valid number.
      NumberUtils.createNumber("ENt$");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14892()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // l~Qew}7JF is not a valid number.
      NumberUtils.createNumber("l~Qew}

public void test14306()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // 0XIllegalAccessExceptQon occurred is not a valid number.
      NumberUtils.createNumber("0XIllegalAccessExceptQon occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8975()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15453()  throws Throwable  {
    try {
      Short short0 = new Short((short)0);
      Number number0 = NumberUtils.createNumber("0");
      NumberUtils numberUtils0 = new NumberUtils();
      boolean boolean0 = NumberUtils.isDigits("0");
      Integer integer0 = new Integer((int) numberUtils0.INTEGER_ONE);
      float float0 = NumberUtils.toFloat("0", 0.0F);
      // Declared exception: java.lang.NumberFormatException
      // (QE is not a valid number.
      NumberUtils.createNumber("(QE");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14307()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // 0X--decompose is not a valid number.
      NumberUtils.createNumber("0X--decompose");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13542()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // e is not a valid number.
      NumberUtils.createNumber("e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15750()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -UD'XZb)=L is not a valid number.
      NumberUtils.createNumber("-UD'XZb)=L");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9785()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      boolean boolean0 = NumberUtils.isDigits("0");
      // Declared exception: java.lang.NumberFormatException
      // [x@p]t%< is not a valid number.
      NumberUtils.createNumber("[x@p]t%<");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7472()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // _Kf-qHJxe is not a valid number.
      NumberUtils.createNumber("_Kf-qHJxe");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4988()  throws Throwable  {
    try {
      String string0 = "...";
      int int0 = NumberUtils.toInt("...");
      boolean boolean0 = NumberUtils.isDigits("+_8K");
      long long0 = (-450L);
      long long1 = 451L;
      long long2 = NumberUtils.max((-1481L), (long) 0, 4143L);
      byte byte0 = NumberUtils.min((byte) (-11), (byte) (-9), (byte) (-37));
      Byte byte1 = new Byte((byte)85);
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4985()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[4];
      byteArray0[3] = (byte)109;
      int int0 = NumberUtils.min((int) (byte)0, 162, 2725);
      boolean boolean0 = NumberUtils.isNumber((String) null);
      Byte byte0 = new Byte((byte)69);
      long long0 = NumberUtils.min((-710L), (-710L), (long) (byte)109);
      Number number0 = NumberUtils.createNumber("--decompose");
      double double0 = NumberUtils.max(2468.41276182, (double) (byte)69, (double) (byte)69);
      long long1 = NumberUtils.toLong("B(N~@]16{{r\"`k", 0L);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("6UyZv:e-3OF;6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3604()  throws Throwable  {
    try {
      String string0 = "0_Z<9f8ec;RDxVq7W7";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("0_Z<9f8ec;RDxVq7W7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12098()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3158()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("Fx-0xq");
      byte[] byteArray0 = new byte[9];
      byteArray0[0] = (byte)91;
      byteArray0[1] = (byte)91;
      byteArray0[2] = (byte)4;
      byteArray0[3] = (byte) (-3);
      byteArray0[4] = (byte)91;
      byteArray0[5] = (byte)91;
      byteArray0[6] = (byte)91;
      NumberUtils numberUtils0 = new NumberUtils();
      byte byte0 = NumberUtils.min((byte) (-21), (byte)122, (byte) (-3));
      int int0 = NumberUtils.min((-275), (int) (byte) (-3), (-1992));
      NumberUtils numberUtils1 = new NumberUtils();
      String string0 = "b?Xyy-?cSup{j~75";
      String string1 = "AD";
      // Declared exception: java.lang.NumberFormatException
      // AD is not a valid number.
      NumberUtils.createNumber_original("AD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3053()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("e]k");
      short short1 = NumberUtils.toShort("NFD", (short)0);
      // Declared exception: java.lang.NumberFormatException
      // NFD is not a valid number.
      NumberUtils.createNumber("NFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3038()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(109, 109, 51);
      boolean boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      byte byte0 = (byte)70;
      byte byte1 = NumberUtils.min((byte)70, (byte)108, (byte)14);
      int[] intArray0 = new int[18];
      intArray0[0] = (int) (byte)70;
      intArray0[1] = 109;
      float float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(");
      boolean boolean1 = NumberUtils.isDigits("-0x");
      boolean boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt");
      long long0 = NumberUtils.min(1L, 1756L, 3569L);
      long long1 = NumberUtils.min(2055L, 979L, (-2081L));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2780()  throws Throwable  {
    try {
      float float0 = NumberUtils.min((-119.50555F), (-119.50555F), (-119.50555F));
      Number number0 = NumberUtils.createNumber_original((String) null);
      // Declared exception: java.lang.NumberFormatException
      // }0e~}u16*,xGd$LQYQQ is not a valid number.
      NumberUtils.createNumber("}0e~}u16*,xGd$LQYQQ");
    }

public void test12098()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3158()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("Fx-0xq");
      byte[] byteArray0 = new byte[9];
      byteArray0[0] = (byte)91;
      byteArray0[1] = (byte)91;
      byteArray0[2] = (byte)4;
      byteArray0[3] = (byte) (-3);
      byteArray0[4] = (byte)91;
      byteArray0[5] = (byte)91;
      byteArray0[6] = (byte)91;
      NumberUtils numberUtils0 = new NumberUtils();
      byte byte0 = NumberUtils.min((byte) (-21), (byte)122, (byte) (-3));
      int int0 = NumberUtils.min((-275), (int) (byte) (-3), (-1992));
      NumberUtils numberUtils1 = new NumberUtils();
      String string0 = "b?Xyy-?cSup{j~75";
      String string1 = "AD";
      // Declared exception: java.lang.NumberFormatException
      // AD is not a valid number.
      NumberUtils.createNumber_original("AD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3053()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("e]k");
      short short1 = NumberUtils.toShort("NFD", (short)0);
      // Declared exception: java.lang.NumberFormatException
      // NFD is not a valid number.
      NumberUtils.createNumber("NFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3038()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(109, 109, 51);
      boolean boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      byte byte0 = (byte)70;
      byte byte1 = NumberUtils.min((byte)70, (byte)108, (byte)14);
      int[] intArray0 = new int[18];
      intArray0[0] = (int) (byte)70;
      intArray0[1] = 109;
      float float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(");
      boolean boolean1 = NumberUtils.isDigits("-0x");
      boolean boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt");
      long long0 = NumberUtils.min(1L, 1756L, 3569L);
      long long1 = NumberUtils.min(2055L, 979L, (-2081L));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2780()  throws Throwable  {
    try {
      float float0 = NumberUtils.min((-119.50555F), (-119.50555F), (-119.50555F));
      Number number0 = NumberUtils.createNumber_original((String) null);
      // Declared exception: java.lang.NumberFormatException
      // }0e~}u16*,xGd$LQYQQ is not a valid number.
      NumberUtils.createNumber("}

public void test3053()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("e]k");
      short short1 = NumberUtils.toShort("NFD", (short)0);
      // Declared exception: java.lang.NumberFormatException
      // NFD is not a valid number.
      NumberUtils.createNumber("NFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3038()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(109, 109, 51);
      boolean boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      byte byte0 = (byte)70;
      byte byte1 = NumberUtils.min((byte)70, (byte)108, (byte)14);
      int[] intArray0 = new int[18];
      intArray0[0] = (int) (byte)70;
      intArray0[1] = 109;
      float float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(");
      boolean boolean1 = NumberUtils.isDigits("-0x");
      boolean boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt");
      long long0 = NumberUtils.min(1L, 1756L, 3569L);
      long long1 = NumberUtils.min(2055L, 979L, (-2081L));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2164()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(102, 102, 51);
      boolean boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      byte byte0 = NumberUtils.min((byte)70, (byte)108, (byte)14);
      int[] intArray0 = new int[18];
      intArray0[0] = (int) (byte)70;
      intArray0[1] = 102;
      intArray0[2] = (int) (byte)108;
      intArray0[3] = (int) (byte)70;
      intArray0[4] = (-1740);
      intArray0[5] = 51;
      intArray0[6] = 51;
      intArray0[7] = (int) (byte)108;
      int int1 = new Byte((byte)14);
      long long0 = NumberUtils.min((long) 70, (long) (byte)70, 0L);
      // Declared exception: java.lang.NumberFormatException
      // java.text.Normalizer is not available is not a valid number.
      NumberUtils.createNumber("java.text.Normalizer is not available");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1301()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(5, 10, (-3122));
      Short short0 = new Short((short)0);
      String string0 = "0";
      Number number0 = NumberUtils.createNumber("0");
      float float0 = NumberUtils.max((-1.0F), (-1.0F), (float) (-3122));
      short short1 = NumberUtils.toShort("0");
      NumberUtils numberUtils0 = new NumberUtils();
      short[] shortArray0 = new short[2];
      shortArray0[0] = (short)0;
      byte byte0 = NumberUtils.min((byte)69, (byte) numberUtils0.BYTE_ZERO, (byte) (-110));
      int int1 = NumberUtils.min(10, (int) numberUtils0.BYTE_ONE, 2147483645);
      NumberUtils numberUtils1 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber_original("b?Xyy-?cSup{j~75");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1209()  throws Throwable  {
    try {
      String string0 = "e]k";
      short short0 = NumberUtils.toShort("e]k");
      String string1 = "-0Xvc6x%\"y@\"}]^atM/>S";
      byte byte0 = (byte) (-64);
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte) (-64);
      byteArray0[1] = (byte) (-64);
      byteArray0[2] = (byte)89;
      byte byte1 = NumberUtils.min(byteArray0);
      byte byte2 = NumberUtils.max(byteArray0);
      // Declared exception: java.lang.NumberFormatException
      // e]k is not a valid number.
      NumberUtils.createNumber("e]k");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1209()  throws Throwable  {
    try {
      String string0 = "e]k";
      short short0 = NumberUtils.toShort("e]k");
      String string1 = "-0Xvc6x%\"y@\"}]^atM/>S";
      byte byte0 = (byte) (-64);
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte) (-64);
      byteArray0[1] = (byte) (-64);
      byteArray0[2] = (byte)89;
      byte byte1 = NumberUtils.min(byteArray0);
      byte byte2 = NumberUtils.max(byteArray0);
      // Declared exception: java.lang.NumberFormatException
      // e]k is not a valid number.
      NumberUtils.createNumber("e]k");
    }

public void test1160()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("sG=2a$k'V\u0007*pd{9");
      boolean boolean1 = NumberUtils.isNumber("RQuS$n&H?a)J=gM6yKD");
      byte byte0 = NumberUtils.min((byte)68, (byte)0, (byte)29);
      Byte byte1 = new Byte((byte)29);
      NumberUtils numberUtils0 = new NumberUtils();
      String string0 = "[a";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"sG=2a$\"
      NumberUtils.createNumber_original("sG=2a$k'V\u0007*pd{9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1132()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("e]k");
      // Declared exception: java.lang.NumberFormatException
      // -0Xvc6x%\"y@\"}]^atM/>S is not a valid number.
      NumberUtils.createNumber("-0Xvc6x%\"y@\"}]^atM/>S");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1132()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("e]k");
      // Declared exception: java.lang.NumberFormatException
      // -0Xvc6x%\"y@\"}]^atM/>S is not a valid number.
      NumberUtils.createNumber("-0Xvc6x%\"y@\"}

public void test712()  throws Throwable  {
    try {
      int int0 = (-3107);
      int int1 = NumberUtils.min(5, 10, (-3107));
      short short0 = (short)0;
      String string0 = "]#3M`";
      short short1 = new Short((short)0);
      String string1 = "0x";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber("0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9245()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"0~n\"
      NumberUtils.createNumber("0x0~n");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test436()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("7KyIen:KZAr<%io");
      float[] floatArray0 = new float[1];
      float float0 = NumberUtils.max(floatArray0);
      boolean boolean1 = NumberUtils.isDigits("^&_~INew+-XL{");
      int int0 = NumberUtils.toInt("7KyIen:KZAr<%io");
      String string0 = null;
      short[] shortArray0 = new short[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array cannot be empty.
      NumberUtils.max(shortArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test86()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.min((byte) (-59), (byte) (-59), (byte) (-105));
      byte byte1 = NumberUtils.toByte("]#3M`");
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) (-59);
      byteArray0[1] = (byte) (-105);
      byteArray0[2] = (byte) (-105);
      byteArray0[3] = (byte) (-105);
      byte byte2 = NumberUtils.min(byteArray0);
      NumberUtils numberUtils0 = new NumberUtils();
      boolean boolean0 = NumberUtils.isNumber("]#3M`");
      // Declared exception: java.lang.NumberFormatException
      // ]#3M` is not a valid number.
      NumberUtils.createNumber_original("]#3M`");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test84()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("");
      String string0 = "A blank string is not a valid number";
      boolean boolean1 = NumberUtils.isDigits("A blank string is not a valid number");
      long long0 = (-2516L);
      long long1 = NumberUtils.max((-2516L), (-2516L), (-503L));
      double double0 = NumberUtils.max(1.0, 1155.03, (double) (-2516L));
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"A blank string is not a valid number\"
      NumberUtils.createLong("A blank string is not a valid number");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test70()  throws Throwable  {
    try {
      String string0 = "IllegalAccessException occurred";
      // Declared exception: java.lang.NumberFormatException
      // IllegalAccessException occurred is not a valid number.
      NumberUtils.createNumber_original("IllegalAccessException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8177()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another is not a valid number.
      NumberUtils.createNumber("Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another");
    }

public void test8177()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another is not a valid number.
      NumberUtils.createNumber("Abo}

public void test8735()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // IllegalAccessException occurred is not a valid number.
      NumberUtils.createNumber("IllegalAccessException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      double double0 = NumberUtils.max(0.0, 2504.8, 0.0);
      byte byte0 = NumberUtils.max((byte)0, (byte)0, (byte)101);
      int[] intArray0 = new int[4];
      intArray0[0] = (int) (byte)101;
      intArray0[1] = (int) (byte)0;
      intArray0[2] = (int) (byte)0;
      intArray0[3] = (int) (byte)101;
      int int0 = NumberUtils.min(intArray0);
      byte[] byteArray0 = new byte[3];
      byteArray0[0] = (byte)101;
      byteArray0[1] = (byte)0;
      byteArray0[2] = (byte)0;
      byte byte1 = NumberUtils.max(byteArray0);
      boolean boolean0 = NumberUtils.isDigits("_lMgoJ 4m");
      // Declared exception: java.lang.NumberFormatException
      // _lMgoJ 4m is not a valid number.
      NumberUtils.createNumber("_lMgoJ 4m");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12477()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("-0X8A1^W!Dq<d");
      // Declared exception: java.lang.NumberFormatException
      // -0X8A1^W!Dq<d is not a valid number.
      NumberUtils.createNumber("-0X8A1^W!Dq<d");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5634()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // QZS.m^s]z]B-dHN is not a valid number.
      NumberUtils.createNumber("QZS.m^s]z]B-dHN");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12871()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber("-0X&d$0($J+5");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13762()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber(".-!Cy&/I3v)Xl0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9329()  throws Throwable  {
    try {
      short[] shortArray0 = new short[6];
      shortArray0[0] = (short)64;
      shortArray0[1] = (short) (-2130);
      shortArray0[2] = (short) (-1);
      shortArray0[3] = (short)8192;
      shortArray0[4] = (short)2287;
      shortArray0[5] = (short)3303;
      short short0 = NumberUtils.min(shortArray0);
      // Declared exception: java.lang.NumberFormatException
      // *UWS5IF is not a valid number.
      NumberUtils.createNumber("*UWS5IF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12915()  throws Throwable  {
    try {
      String string0 = "nztH:RqVVF";
      // Declared exception: java.lang.NumberFormatException
      // nztH:RqVVF is not a valid number.
      NumberUtils.createNumber("nztH:RqVVF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9916()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // E|:j]DkM'=dqc[4$e is not a valid number.
      NumberUtils.createNumber("E|:j]DkM'=dqc[4$e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}