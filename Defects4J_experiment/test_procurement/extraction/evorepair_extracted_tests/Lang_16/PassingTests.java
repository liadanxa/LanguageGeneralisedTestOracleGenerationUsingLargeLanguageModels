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

public void test15483()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      float float0 = NumberUtils.max((-129.93758F), Float.NaN, 1.5145665F);
      NumberUtils numberUtils0 = new NumberUtils();
      Integer integer0 = new Integer((-1268));
      NumberUtils numberUtils1 = new NumberUtils();
      String string0 = "Vff";
      // Declared exception: java.lang.NumberFormatException
      // Vff is not a valid number.
      NumberUtils.createNumber_original("Vff");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15879()  throws Throwable  {
    try {
      String string0 = "0";
      Number number0 = NumberUtils.createNumber("0");
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // boDZj+~ is not a valid number.
      NumberUtils.createNumber_original("boDZj+~");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14508()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // boDZj+~ is not a valid number.
      NumberUtils.createNumber_original("boDZj+~");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13586()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0");
      byte byte0 = NumberUtils.min((byte) (-39), (byte)94, (byte) (-39));
      int int0 = NumberUtils.min((-3099), 54, (int) (byte) (-39));
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber_original("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2123()  throws Throwable  {
    try {
      int int0 = NumberUtils.min(1528, (-1), 2725);
      boolean boolean0 = NumberUtils.isNumber((String) null);
      byte byte0 = NumberUtils.min((byte)5, (byte) (-35), (byte)1);
      int int1 = NumberUtils.min((-1), 1, 372);
      NumberUtils numberUtils0 = new NumberUtils();
      Number number0 = NumberUtils.createNumber((String) null);
      boolean boolean1 = NumberUtils.isDigits("Threshold must not be negative");
      BigInteger bigInteger0 = NumberUtils.createBigInteger((String) null);
      Number number1 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"The stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM\"
      NumberUtils.createNumber_original("0xThe stripAccents(CharSequence) method requires at least Java 1.6 or a Sun JVM");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8776()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // ]e is not a valid number.
      NumberUtils.createNumber_original("]e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12926()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // ]n is not a valid number.
      NumberUtils.createNumber_original("]n");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12580()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0Xe is not a valid number.
      NumberUtils.createNumber_original("0Xe");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13696()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // QlD is not a valid number.
      NumberUtils.createNumber_original("QlD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3058()  throws Throwable  {
    try {
      String string0 = "--b-yk/.$W1=?(\\u\\-`";
      double double0 = NumberUtils.toDouble(string0, (double) (short)0);
      short[] shortArray0 = new short[8];
      shortArray0[0] = (short) (-1826);
      shortArray0[1] = (short)0;
      shortArray0[2] = (short) (-1826);
      shortArray0[3] = (short) (-1826);
      shortArray0[4] = (short)0;
      shortArray0[6] = (short)0;
      shortArray0[7] = (short)0;
      short short0 = NumberUtils.min(shortArray0);
      boolean boolean0 = NumberUtils.isDigits(string0);
      short short1 = NumberUtils.max(shortArray0);
      Number number0 = NumberUtils.createNumber(string0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber_original("0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13195()  throws Throwable  {
    try {
      String string0 = "\"6-1FTp#IW4";
      long long0 = NumberUtils.toLong("\"6-1FTp#IW4", 1L);
      Number number0 = NumberUtils.createNumber((String) null);
      long[] longArray0 = new long[8];
      boolean boolean0 = NumberUtils.isDigits("4kG*4l`q6.y");
      longArray0[1] = 1L;
      longArray0[5] = 0L;
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"\"6-1FTp#IW4\"
      NumberUtils.createInteger("\"6-1FTp#IW4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13223()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber_original("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1018()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      int int0 = NumberUtils.toInt((String) null, (-472));
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) (-472);
      doubleArray0[1] = (double) (-472);
      doubleArray0[2] = (double) (-472);
      doubleArray0[3] = (double) (-472);
      doubleArray0[4] = (double) (-472);
      doubleArray0[5] = (double) (-472);
      doubleArray0[6] = (double) (-472);
      double double0 = NumberUtils.max(doubleArray0);
      byte byte0 = NumberUtils.toByte((String) null, (byte) (-26));
      byte[] byteArray0 = new byte[7];
      byteArray0[0] = (byte) (-26);
      byteArray0[1] = (byte) (-26);
      byte byte1 = (byte) (-99);
      byteArray0[2] = (byte) (-99);
      byteArray0[3] = (byte)2;
      byteArray0[4] = (byte) (-26);
      byteArray0[5] = (byte) (-26);
      byteArray0[6] = (byte) (-26);
      byte byte2 = NumberUtils.max(byteArray0);
      double double1 = NumberUtils.max(doubleArray0);
      float[] floatArray0 = new float[4];
      floatArray0[0] = (float) (byte) (-26);
      floatArray0[1] = 0.0F;
      floatArray0[2] = (float) (byte) (-26);
      floatArray0[3] = (float) (byte)2;
      float float0 = NumberUtils.max(floatArray0);
      double double2 = NumberUtils.min(doubleArray0);
      // Declared exception: java.lang.NumberFormatException
      // M.[ShAJzod is not a valid number.
      NumberUtils.createNumber_original("M.[ShAJzod");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13431()  throws Throwable  {
    try {
      String string0 = "0f";
      Float float0 = NumberUtils.FLOAT_MINUS_ONE;
      Number number0 = NumberUtils.createNumber("0f");
      // Declared exception: java.lang.NumberFormatException
      // 0X0Xec is not a valid number.
      NumberUtils.createNumber_original("0X0Xec");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12886()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // java.txt.Normalizer$Form is not a valid number.
      NumberUtils.createNumber_original("java.txt.Normalizer$Form");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11649()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber_original((String) null);
      long long0 = NumberUtils.toLong("0XMinimum abbreviation width is 4", (-612L));
      Long long1 = new Long((-612L));
      Number number1 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("0XMinimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13363()  throws Throwable  {
    try {
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // java.text.Normalizer$Form is not a valid number.
      NumberUtils.createNumber_original("java.text.Normalizer$Form");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6069()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.min((byte)43, (byte)43, (byte)43);
      float float0 = NumberUtils.toFloat((String) null, (float) (byte)43);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0Xef is not a valid number.
      NumberUtils.createNumber_original("0Xef");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12322()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("q._V%M", (-3.6434193F));
      Float float1 = new Float((-3.6434193F));
      Number number0 = NumberUtils.createNumber("--S~2Gh6O~>(");
      // Declared exception: java.lang.NumberFormatException
      // U:X:Z+$~$RX is not a valid number.
      NumberUtils.createNumber_original("U:X:Z+$~$RX");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6275()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("q._V%M", (-3.6434193F));
      float float1 = NumberUtils.toFloat("NFD", (-3.6434193F));
      long long0 = NumberUtils.toLong("$+ae\u0000hdbA7FE7S;_", 622L);
      Long long1 = new Long(622L);
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = new Short((short)0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"' (&6E\"
      NumberUtils.createNumber_original("0' (&6Eze!`9>]n4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11958()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("--X$:p;'dd");
      Number number0 = NumberUtils.createNumber("--X$:p;'dd");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"[Dfects4J_BugReport_Violation]\"
      NumberUtils.createInteger("[Dfects4J_BugReport_Violation]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1615()  throws Throwable  {
    try {
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = 1.0;
      doubleArray0[1] = (-1.0);
      doubleArray0[2] = 479.3690238319;
      doubleArray0[3] = (-1.0);
      float[] floatArray0 = new float[4];
      floatArray0[0] = 250.338F;
      floatArray0[1] = 766.8668F;
      floatArray0[2] = 0.0F;
      floatArray0[3] = 2112.1655F;
      float float0 = NumberUtils.min(floatArray0);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"0Xec\"
      NumberUtils.createNumber_original("0x0Xec");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7584()  throws Throwable  {
    try {
      byte byte0 = (byte) (-9);
      byte byte1 = NumberUtils.max((byte) (-9), (byte) (-9), (byte) (-50));
      byte[] byteArray0 = new byte[2];
      byteArray0[1] = (byte) (-9);
      byteArray0[1] = (byte) (-9);
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // @m&g^~#Oq`LF is not a valid number.
      NumberUtils.createNumber_original("@m&g^~#Oq`LF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9192()  throws Throwable  {
    try {
      Byte byte0 = new Byte((byte) (-9));
      byte[] byteArray0 = new byte[2];
      byteArray0[0] = (byte) byte0;
      byteArray0[1] = (byte) (-9);
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12886_dup1()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.max((byte)17, (byte)17, (byte) (-95));
      Number number0 = NumberUtils.createNumber("-0.");
      // Declared exception: java.lang.NumberFormatException
      // B<N>: is not a valid number.
      NumberUtils.createNumber_original("B<N>:");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12265()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // mHT is not a valid number.
      NumberUtils.createNumber_original("mHT");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10766()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // 9dM)D;>dAc is not a valid number.
      NumberUtils.createNumber_original("9dM)D;>dAc");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12040()  throws Throwable  {
    try {
      float float0 = NumberUtils.min((float) (short)0, (float) (short)0, 120.0F);
      Byte byte0 = NumberUtils.BYTE_MINUS_ONE;
      Number number0 = NumberUtils.createNumber("-0");
      String string0 = "Minimum abbreviation width with offset is 7";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7482()  throws Throwable  {
    try {
      float float0 = NumberUtils.min((float) (short)0, (float) (short)0, 120.0F);
      Byte byte0 = new Byte((byte) (-6));
      boolean boolean0 = NumberUtils.isDigits("8T@C<%z5h2/[Z");
      Number number0 = NumberUtils.createNumber("-0");
      int[] intArray0 = new int[1];
      intArray0[0] = (int) (byte) (-6);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width with offset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4743()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.max((byte) (-9), (byte) (-9), (byte) (-50));
      byte[] byteArray0 = new byte[2];
      byteArray0[0] = (byte) (-9);
      byteArray0[1] = (byte) (-9);
      Number number0 = NumberUtils.createNumber("-0");
      int int0 = NumberUtils.toInt("...", 1927);
      long long0 = NumberUtils.toLong("...");
      // Declared exception: java.lang.NumberFormatException
      // @m&g^~#Oq`LF is not a valid number.
      NumberUtils.createNumber_original("@m&g^~#Oq`LF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10596()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("q._V%M", (-3.6434193F));
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber_original("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1496()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("q._V%M", (-3.6434193F));
      double double0 = new Float((-3.6434193F));
      BigDecimal bigDecimal0 = NumberUtils.createBigDecimal((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // The Array must not be null is not a valid number.
      NumberUtils.createNumber_original("The Array must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      String string0 = "--";
      boolean boolean0 = NumberUtils.isNumber("--");
      double double0 = NumberUtils.max((-1386.161184516104), 1.0, (-1386.161184516104));
      short short0 = NumberUtils.min((short)32, (short)552, (short)140);
      Number number0 = NumberUtils.createNumber("--");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"Ille\"
      NumberUtils.createBigInteger("IllegalAccessException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10591()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--The ArrPy must nor 8e null");
      Number number1 = NumberUtils.createNumber("--The ArrPy must nor 8e null");
      // Declared exception: java.lang.NumberFormatException
      // EV\"6B+&U&<jyN;H is not a valid number.
      NumberUtils.createNumber_original("EV\"6B+&U&<jyN;H");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14786()  throws Throwable  {
    try {
      String string0 = "--V$'HO;2EsSm&nV+z^w5";
      Number number0 = NumberUtils.createNumber("--V$'HO;2EsSm&nV+z^w5");
      // Declared exception: java.lang.NumberFormatException
      //  Rf is not a valid number.
      NumberUtils.createNumber_original(" Rf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13795()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("7");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original(":'Q.Xee9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14117()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      int int0 = NumberUtils.min(intArray0);
      Number number0 = NumberUtils.createNumber("--");
      // Declared exception: java.lang.NumberFormatException
      // z*6Fh2MF is not a valid number.
      NumberUtils.createNumber_original("z*6Fh2MF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3391()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.toByte("glwF 5<*ibrd$a", (byte) (-72));
      int[] intArray0 = new int[4];
      intArray0[0] = (int) (byte) (-72);
      intArray0[1] = (int) (byte) (-66);
      intArray0[2] = (int) (byte) (-66);
      intArray0[3] = (int) (byte) (-66);
      int int0 = NumberUtils.min(intArray0);
      Number number0 = NumberUtils.createNumber("-0Xa5");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"IllegalArgumentException occurred\"
      NumberUtils.createLong("IllegalArgumentException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3095()  throws Throwable  {
    try {
      double double0 = NumberUtils.toDouble("NFD", 914.03370813803);
      Byte byte0 = new Byte((byte) (-5));
      Number number0 = NumberUtils.createNumber("--<$m>OM.t");
      // Undeclared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createBigDecimal("?LmCC8nH9P6v");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      double double0 = NumberUtils.min((-1834.9393285947701), 1767.393495857987, (-1834.9393285947701));
      Integer integer0 = NumberUtils.createInteger((String) null);
      double double1 = 0.0;
      double double2 = NumberUtils.min(0.0, (-1834.9393285947701), (-1448.128));
      Double double3 = NumberUtils.createDouble((String) null);
      double double4 = 1023.794271;
      double double5 = NumberUtils.toDouble("0x", 1023.794271);
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.max((short[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11934()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      Number number1 = NumberUtils.createNumber_original((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0X},B?Crzyvy(MEMm?5:F is not a valid number.
      NumberUtils.createNumber_original("0X}

public void test15824()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      Number number1 = NumberUtils.createNumber_original((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0X},B?rzyyy(MEMm?5:F is not a valid number.
      NumberUtils.createNumber_original("0X}

public void test36()  throws Throwable  {
    try {
      long[] longArray0 = new long[5];
      longArray0[0] = 2922L;
      longArray0[1] = 0L;
      longArray0[2] = (-1285L);
      longArray0[3] = 0L;
      longArray0[4] = 1850L;
      long long0 = NumberUtils.max(longArray0);
      long long1 = NumberUtils.min(longArray0);
      float float0 = NumberUtils.toFloat((String) null, (-485.0F));
      byte byte0 = (byte) (-48);
      byte byte1 = (byte) (-123);
      byte byte2 = NumberUtils.min((byte) (-48), (byte) (-123), (byte) (-48));
      Number number0 = NumberUtils.createNumber((String) null);
      int int0 = 0;
      int int1 = NumberUtils.min(0, (int) (byte) (-123), (int) (byte) (-123));
      String string0 = "";
      // Undeclared exception: java.lang.NumberFormatException
      // Zero length BigInteger
      NumberUtils.createBigInteger("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13373()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      String string0 = "F'f";
      // Declared exception: java.lang.NumberFormatException
      // F'f is not a valid number.
      NumberUtils.createNumber_original("F'f");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15165()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--V[P");
      // Declared exception: java.lang.NumberFormatException
      // :>:bgE.}vd\u0001i is not a valid number.
      NumberUtils.createNumber_original(":>:bgE.}

public void test10098()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--V[P");
      // Declared exception: java.lang.NumberFormatException
      // java.text.Normalizer is not available is not a valid number.
      NumberUtils.createNumber_original("java.text.Normalizer is not available");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10937()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--V[P");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("E2");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2312()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Og`u is not a valid number.
      NumberUtils.createNumber_original("Og`u");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10263()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // [De is not a valid number.
      NumberUtils.createNumber_original("[De");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13546()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("1F");
      // Declared exception: java.lang.NumberFormatException
      // C!T is not a valid number.
      NumberUtils.createNumber_original("C!T");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10579()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      Number number0 = NumberUtils.createNumber("--W)J&k:50.s,yO=rc");
      Long long0 = new Long((long) numberUtils0.LONG_ZERO);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10738()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("9");
      // Declared exception: java.lang.NumberFormatException
      // (&+~#[Y? is not a valid number.
      NumberUtils.createNumber_original("(&+~#[Y?");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12242()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("9");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("OK6_ )e})v8A$&,6");
    }

public void test8736()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("9");
      byte[] byteArray0 = new byte[6];
      byte byte0 = (byte)113;
      byteArray0[0] = (byte)113;
      byte byte1 = (byte)0;
      byteArray0[1] = (byte)0;
      byteArray0[2] = (byte)5;
      byteArray0[3] = (byte)57;
      byte byte2 = new Byte((byte)57);
      String string0 = "Minimum abbreviation width with offset is 7";
      boolean boolean0 = NumberUtils.isNumber("99'L1");
      long long0 = NumberUtils.toLong("VH}", (-498L));
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width with offset is 7");
    }

public void test10829()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--U5NecL3");
      String string0 = "Minimum abbreviation width with ofset is 7";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width with ofset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13915()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--U5NecL3");
      String string0 = "Minimum abbreviation width with omset is 7";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("Minimum abbreviation width with omset is 7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11311()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber(" RS'U*");
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber_original("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9636()  throws Throwable  {
    try {
      int int0 = NumberUtils.toInt("vF");
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber_original("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11928()  throws Throwable  {
    try {
      short short0 = NumberUtils.min((short)256, (short)256, (short)256);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0X0Xec is not a valid number.
      NumberUtils.createNumber_original("0X0Xec");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1900()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("", (short)43);
      long long0 = NumberUtils.toLong("/Cm");
      byte[] byteArray0 = new byte[1];
      byteArray0[0] = (byte)120;
      byte byte0 = NumberUtils.max(byteArray0);
      long long1 = NumberUtils.min((-358L), (long) (short)43, 0L);
      float float0 = NumberUtils.toFloat(":?xkI#");
      Number number0 = NumberUtils.createNumber("-0");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"j\"
      NumberUtils.createBigInteger("java.text.Normalizer is not available");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48()  throws Throwable  {
    try {
      byte byte0 = (byte)5;
      byte byte1 = NumberUtils.min((byte)5, (byte)46, (byte)46);
      double double0 = NumberUtils.max(3310.25947721, (double) (byte)5, (double) (byte)5);
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"lj,Q(0R\"
      NumberUtils.createInteger("lj,Q(0R");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13340()  throws Throwable  {
    try {
      Short short0 = NumberUtils.SHORT_MINUS_ONE;
      Number number0 = NumberUtils.createNumber("-0");
      // Declared exception: java.lang.NumberFormatException
      // ec is not a valid number.
      NumberUtils.createNumber_original("ec");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13014()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      Float float0 = NumberUtils.FLOAT_MINUS_ONE;
      // Declared exception: java.lang.NumberFormatException
      // Strings must not be null is not a valid number.
      NumberUtils.createNumber_original("Strings must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7639()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("6");
      long[] longArray0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      NumberUtils.max((long[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2644()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("");
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = NumberUtils.toByte("-0X", (byte) (-13));
      byte[] byteArray0 = new byte[8];
      byteArray0[1] = (byte) (-13);
      byteArray0[2] = (byte) (-13);
      byteArray0[4] = (byte) (-13);
      byteArray0[5] = (byte) (-1);
      byteArray0[7] = (byte) (-116);
      byte byte1 = NumberUtils.max(byteArray0);
      // Declared exception: java.lang.NumberFormatException
      // -0X is not a valid number.
      NumberUtils.createNumber_original("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8297()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--`!sL");
      String string0 = "#Ct ie7";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("#Ct ie7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4647()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      float float0 = (-2788.463F);
      Number number0 = NumberUtils.createNumber((String) null);
      float[] floatArray0 = new float[9];
      floatArray0[0] = (float) (byte)28;
      floatArray0[1] = (-942.49744F);
      floatArray0[2] = (float) (short)numberUtils0.SHORT_ONE;
      floatArray0[3] = (float) (byte)28;
      floatArray0[4] = 50.306F;
      floatArray0[5] = (float) (byte)28;
      floatArray0[6] = (float) (byte)numberUtils0.BYTE_MINUS_ONE;
      floatArray0[7] = (float) numberUtils0.FLOAT_ONE;
      floatArray0[8] = (-2788.463F);
      float float1 = NumberUtils.min(floatArray0);
      float float2 = NumberUtils.max((-2788.463F), (float) numberUtils0.SHORT_ZERO, (-942.49744F));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"Ct iX7\"
      NumberUtils.createNumber_original("Ct iX7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10847()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // o+Fl%8:x-^O is not a valid number.
      NumberUtils.createNumber_original("o+Fl%8:x-^O");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13438()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort((String) null);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Threshold must not be negative is not a valid number.
      NumberUtils.createNumber_original("Threshold must not be negative");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13405()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("0.");
      Float float0 = new Float((-1.0));
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"1eK9(y\"
      NumberUtils.createBigInteger("1eK9(y#K,]H?<U}");
    }

public void test11993()  throws Throwable  {
    try {
      String string0 = null;
      boolean boolean0 = NumberUtils.isNumber((String) null);
      Number number0 = NumberUtils.createNumber("7");
      double[] doubleArray0 = new double[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array cannot be empty.
      NumberUtils.max(doubleArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1229()  throws Throwable  {
    try {
      long[] longArray0 = new long[5];
      long long0 = (-1L);
      longArray0[1] = (-1L);
      long long1 = NumberUtils.min(longArray0);
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = NumberUtils.toByte("*BVHE4}!o_![)9nE!8", (byte)123);
      boolean boolean0 = NumberUtils.isNumber("*BVHE4}

public void test12725()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // defects4j.instrumentation.enabled is not a valid number.
      NumberUtils.createNumber_original("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14369()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--");
      // Declared exception: java.lang.NumberFormatException
      // G:E*SsFR77&6'hfF is not a valid number.
      NumberUtils.createNumber_original("G:E*SsFR77&6'hfF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12712()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber_original("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13750()  throws Throwable  {
    try {
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // .YWbZet|Y is not a valid number.
      NumberUtils.createNumber_original(".YWbZet|Y");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14917()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // 0Gq is not a valid number.
      NumberUtils.createNumber_original("0Gq");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9717()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--!7!Fqnv");
      // Declared exception: java.lang.NumberFormatException
      // _^is#s#DaVRu:7 RM< is not a valid number.
      NumberUtils.createNumber_original("_^is#s#DaVRu:7 RM<");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12995()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("0XM<}!Hne /P*zgI$bR*4");
    }

public void test4816()  throws Throwable  {
    try {
      long[] longArray0 = new long[2];
      longArray0[0] = (-541L);
      longArray0[1] = (-541L);
      long long0 = NumberUtils.max(longArray0);
      Number number0 = NumberUtils.createNumber("-0");
      Byte byte0 = NumberUtils.BYTE_MINUS_ONE;
      boolean boolean0 = NumberUtils.isDigits("-0x&^xBR_j[A^,VJp|rl");
      Number number1 = NumberUtils.createNumber("--");
      byte byte1 = NumberUtils.toByte("--");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"s8x\"K|tMzs#,gMvPO'M\"
      NumberUtils.createFloat("s8x\"K|tMzs#,gMvPO'M");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3204()  throws Throwable  {
    try {
      Double double0 = NumberUtils.createDouble((String) null);
      byte[] byteArray0 = new byte[2];
      byteArray0[0] = (byte)0;
      byteArray0[1] = (byte)0;
      long[] longArray0 = new long[9];
      longArray0[0] = (long) (byte)0;
      longArray0[2] = (long) (byte)0;
      longArray0[3] = (long) (byte)0;
      longArray0[4] = (long) (byte)0;
      longArray0[5] = (long) (byte)0;
      longArray0[6] = (-541L);
      longArray0[7] = (long) (byte)0;
      longArray0[8] = (long) (byte)0;
      long long0 = NumberUtils.max(longArray0);
      Number number0 = NumberUtils.createNumber((String) null);
      Byte byte0 = NumberUtils.BYTE_MINUS_ONE;
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original("o%z`l2.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13686()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("");
      double double0 = NumberUtils.max((-813.0), (double) 0L, (-813.0));
      NumberUtils numberUtils0 = new NumberUtils();
      Float float1 = new Float((double) numberUtils0.SHORT_ONE);
      Long long0 = new Long((long) numberUtils0.BYTE_ONE);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // B=J=rN>b#UNL is not a valid number.
      NumberUtils.createNumber_original("B=J=rN>b#UNL");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11724()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("");
      double double0 = NumberUtils.max((-813.0), (double) (-1408L), (-813.0));
      NumberUtils numberUtils0 = new NumberUtils();
      Float float1 = new Float((double) numberUtils0.SHORT_ONE);
      Long long0 = new Long((long) numberUtils0.BYTE_ONE);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // B=J=rN>b#UNL is not a valid number.
      NumberUtils.createNumber_original("B=J=rN>b#UNL");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11260()  throws Throwable  {
    try {
      String string0 = "--";
      Number number0 = NumberUtils.createNumber("--");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original(".");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13086()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("--");
      String string0 = "SecurityException occurre";
      // Declared exception: java.lang.NumberFormatException
      // SecurityException occurre is not a valid number.
      NumberUtils.createNumber_original("SecurityException occurre");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13816()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      Number number1 = NumberUtils.createNumber_original((String) null);
      // Declared exception: java.lang.NumberFormatException
      // SecurityException occurred is not a valid number.
      NumberUtils.createNumber_original("SecurityException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12085()  throws Throwable  {
    try {
      String string0 = "--";
      Number number0 = NumberUtils.createNumber("--");
      // Declared exception: java.lang.NumberFormatException
      // SecurityException occurred is not a valid number.
      NumberUtils.createNumber_original("SecurityException occurred");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3869()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("");
      long[] longArray0 = new long[6];
      longArray0[1] = (-1537L);
      longArray0[5] = (-2715L);
      longArray0[3] = (-2715L);
      longArray0[4] = (-1537L);
      long long0 = NumberUtils.min(longArray0);
      Number number0 = NumberUtils.createNumber((String) null);
      byte byte0 = (byte) (-36);
      boolean boolean1 = NumberUtils.isDigits(".M!.");
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_original(".M!.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11172()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.min((short)76, (short) (-1099), (short) (-1099));
      Number number1 = NumberUtils.createNumber_original("--");
      Short short1 = new Short((short) (-1099));
      boolean boolean0 = NumberUtils.isNumber((String) null);
      Number number2 = NumberUtils.createNumber_original("--");
      // Declared exception: java.lang.NumberFormatException
      // C?Djfnf,1JXXg+$>F is not a valid number.
      NumberUtils.createNumber_original("C?Djfnf,1JXXg+$>F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11582()  throws Throwable  {
    try {
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      boolean boolean0 = NumberUtils.isDigits((String) null);
      // Declared exception: java.lang.NumberFormatException
      // NcD is not a valid number.
      NumberUtils.createNumber_original("NcD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8344()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.min((short)76, (short) (-1099), (short) (-1099));
      Number number1 = NumberUtils.createNumber_original("--");
      boolean boolean0 = NumberUtils.isNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // Strings must not be null is not a valid number.
      NumberUtils.createNumber_original("Strings must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11241()  throws Throwable  {
    try {
      String string0 = null;
      Number number0 = NumberUtils.createNumber((String) null);
      boolean boolean0 = NumberUtils.isNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // NFD is not a valid number.
      NumberUtils.createNumber_original("NFD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10676()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.min((short)76, (short) (-1099), (short) (-1099));
      Number number1 = NumberUtils.createNumber_original("--");
      Short short1 = new Short((short) (-1099));
      boolean boolean0 = NumberUtils.isNumber((String) null);
      Number number2 = NumberUtils.createNumber_original("--");
      // Declared exception: java.lang.NumberFormatException
      // C?Djfnf,1JXbv+$>F is not a valid number.
      NumberUtils.createNumber_original("C?Djfnf,1JXbv+$>F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4232()  throws Throwable  {
    try {
      double double0 = NumberUtils.min(4281.0, 4281.0, 4281.0);
      Number number0 = NumberUtils.createNumber((String) null);
      short short0 = NumberUtils.min((short)76, (short) (-1099), (short) (-1099));
      byte byte0 = (byte)120;
      byte byte1 = (byte) (-34);
      byte byte2 = NumberUtils.min((byte)120, (byte)120, (byte) (-34));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"6#!'~460\"
      NumberUtils.createNumber_original("6#!'~460");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11505()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("---0X--");
      byte byte0 = NumberUtils.toByte("---0X--");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.math.NumberUtils is not a valid number.
      NumberUtils.createNumber_original("org.apache.commons.lang3.math.NumberUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16672()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // )epf is not a valid number.
      NumberUtils.createNumber_original(")epf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16812()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      boolean boolean0 = NumberUtils.isDigits("Y oG`=q&1d@C");
      // Declared exception: java.lang.NumberFormatException
      // e is not a valid number.
      NumberUtils.createNumber_original("e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15815_dup1()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // p{InCombiningDiacriticalMarks}+ is not a valid number.
      NumberUtils.createNumber_original("p{InCombiningDiacriticalMarks}+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7563()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber("6");
      boolean boolean0 = NumberUtils.isDigits("6");
      Number number1 = NumberUtils.createNumber_original("6");
      boolean boolean1 = NumberUtils.isDigits("...");
      // Undeclared exception: java.lang.NumberFormatException
      // multiple points
      NumberUtils.createDouble("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7209()  throws Throwable  {
    try {
      NumberUtils numberUtils0 = new NumberUtils();
      boolean boolean0 = NumberUtils.isDigits("z,o#w$ky;f[Tb0eil");
      double double0 = NumberUtils.min((-3114.3), (double) numberUtils0.DOUBLE_ONE, (double) numberUtils0.FLOAT_ONE);
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // z,o#w$ky;f[Tb0eil is not a valid number.
      NumberUtils.createNumber_original("z,o#w$ky;f[Tb0eil");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}