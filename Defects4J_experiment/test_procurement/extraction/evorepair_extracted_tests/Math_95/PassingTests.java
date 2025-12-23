// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.math.distribution.FDistributionImpl;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test62609()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.26967451324401, Double.NaN);
      double double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401);
      double double1 = fDistributionImpl0.getInitialDomain(1.26967451324401);
      double double2 = fDistributionImpl0.cumulativeProbability(Double.NaN);
      double double3 = fDistributionImpl0.getInitialDomain(Double.NaN);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.1045430613475917);
      double double4 = fDistributionImpl0.getDomainUpperBound(1.26967451324401);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66()  throws Throwable  {
    try {
      double double0 = 257.0969;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(257.0969, 257.0969);
      double double1 = fDistributionImpl0.cumulativeProbability(385.67256, 385.67256);
      double double2 = fDistributionImpl0.getInitialDomain((-0.4919138160976202));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(257.0969);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1091()  throws Throwable  {
    try {
      double double0 = 4391.9311519214;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4391.9311519214, 4391.9311519214);
      double double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214);
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214);
      double double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = fDistributionImpl0.getInitialDomain(377.148838);
      double double6 = fDistributionImpl0.getInitialDomain((-83.51715065813107));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1869.167493609667);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(4391.9311519214);
      double double7 = fDistributionImpl0.cumulativeProbability(4391.9311519214);
      double double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(4391.9311519214, 4.7421875);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(358.793179103, 358.793179103);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(358.793179103);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(865.912);
      double double0 = fDistributionImpl0.getInitialDomain(865.912);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.cumulativeProbability(0.0, 3963.8);
      double double3 = fDistributionImpl0.getInitialDomain_original(0.0);
      double double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-2458.47107285));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(14.136097974741746, 14.136097974741746);
      double double0 = fDistributionImpl0.cumulativeProbability(14.136097974741746, 14.136097974741746);
      double double1 = fDistributionImpl0.cumulativeProbability(14.136097974741746);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746);
      double double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double3 = 4.652362892704858E-5;
      double double4 = fDistributionImpl0.getInitialDomain((-4334.71656823));
      double double5 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5);
      double double6 = fDistributionImpl0.cumulativeProbability(0.9999940249350625);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.4999955973461078);
      double double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double8 = fDistributionImpl0.getDomainUpperBound(0.4999955973461078);
      double double9 = fDistributionImpl0.getInitialDomain((-47.96091));
      double double10 = fDistributionImpl0.cumulativeProbability(4.488642569597024E-28);
      double double11 = 0.0;
      fDistributionImpl0.setNumeratorDegreesOfFreedom(14.136097974741746);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(1.7976931348623157E308, 14.136097974741746);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      double double0 = 4391.9311519214;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4391.9311519214, 4391.9311519214);
      double double1 = fDistributionImpl0.cumulativeProbability((-3187.3280221));
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214);
      double double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667);
      double double4 = 483.59644;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(483.59644);
      double double5 = fDistributionImpl0.getInitialDomain(377.148838);
      double double6 = fDistributionImpl0.getInitialDomain((-83.51715065813107));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1869.167493609667);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(4391.9311519214);
      double double7 = fDistributionImpl0.cumulativeProbability(4391.9311519214);
      double double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(4391.9311519214, 4.7421875);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61703()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(0.0);
      double double2 = fDistributionImpl0.getInitialDomain(0.0);
      double double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618);
      double double4 = fDistributionImpl0.cumulativeProbability(437.4502497681614);
      double double5 = fDistributionImpl0.getInitialDomain((-247.58412486));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.000421297833535);
      double double6 = fDistributionImpl0.cumulativeProbability(1861.8, Double.NaN);
      double double7 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(668.7884979893523, 1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6916()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(0.0);
      double double2 = fDistributionImpl0.getInitialDomain(0.0);
      double double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618);
      double double4 = fDistributionImpl0.getInitialDomain((-247.58412486));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.000421297833535);
      double double5 = fDistributionImpl0.cumulativeProbability(1861.8, Double.NaN);
      double double6 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(668.7884979893523, 1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33()  throws Throwable  {
    try {
      double double0 = 4882.751022463;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4882.751022463, 1951.691);
      double double1 = fDistributionImpl0.cumulativeProbability(1951.691, 2225.0);
      double double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double3 = fDistributionImpl0.getInitialDomain(4882.751022463);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(2225.0, 1.0010258035760538);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2211.3091218, 743.8895887977);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2211.3091218);
      double double0 = fDistributionImpl0.getInitialDomain((-2842.5874795));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-2842.5874795));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2420()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-688.098326));
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.cumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double6 = fDistributionImpl0.getInitialDomain(0.0);
      FDistributionImpl fDistributionImpl1 = null;
      fDistributionImpl1 = new FDistributionImpl(Double.NaN, (-2096.06529651));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1633()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-688.098326));
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.cumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double6 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double7 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double8 = fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double9 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double10 = fDistributionImpl0.getInitialDomain_original(Double.NaN);
      double double11 = fDistributionImpl0.getInitialDomain_original((-1188.0));
      double double12 = fDistributionImpl0.getDomainUpperBound(Double.POSITIVE_INFINITY);
      FDistributionImpl fDistributionImpl1 = null;
      fDistributionImpl1 = new FDistributionImpl((-821.4768194899358), 3515.1025);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test89()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4105.6442002161, 4105.6442002161);
      double double0 = fDistributionImpl0.getInitialDomain(4105.6442002161);
      double double1 = fDistributionImpl0.getInitialDomain(4105.6442002161);
      double double2 = fDistributionImpl0.cumulativeProbability(4105.6442002161);
      double double3 = fDistributionImpl0.cumulativeProbability(4105.6442002161);
      double double4 = fDistributionImpl0.cumulativeProbability(0.0);
      double double5 = fDistributionImpl0.cumulativeProbability(0.0);
      double double6 = fDistributionImpl0.cumulativeProbability(1.0);
      double double7 = fDistributionImpl0.getDomainLowerBound(1.7976931348623157E308);
      double double8 = Double.POSITIVE_INFINITY;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      double double9 = fDistributionImpl0.cumulativeProbability(0.0);
      double double10 = fDistributionImpl0.inverseCumulativeProbability(1.0E-14);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.0, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test55()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 2730.280822035225);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2158.30171983878);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2730.280822035225);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2730.280822035225);
      double double0 = fDistributionImpl0.cumulativeProbability(288.7446, 2158.30171983878);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2371.31718563);
      double double1 = fDistributionImpl0.getInitialDomain((-224.7857));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(2730.280822035225);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test45()  throws Throwable  {
    try {
      double double0 = 907.31847518;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(6903.92438, 907.31847518);
      double double1 = fDistributionImpl0.cumulativeProbability(907.31847518);
      double double2 = fDistributionImpl0.getInitialDomain(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double4 = fDistributionImpl0.getInitialDomain(0.0);
      double double5 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double6 = (-351.16649890148125);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-351.16649890148125));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3992.14627246, 3992.14627246);
      double double0 = fDistributionImpl0.getInitialDomain((-188.13838));
      double double1 = fDistributionImpl0.cumulativeProbability((-129.09836915040157));
      double double2 = fDistributionImpl0.cumulativeProbability((-129.09836915040157));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2025()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = 1719.1138;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138);
      double double2 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double3 = fDistributionImpl0.cumulativeProbability((-59.59796035547549));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138);
      double double4 = 2017.7054612;
      double double5 = fDistributionImpl0.getDomainUpperBound((-1954.7998020664832));
      double double6 = 0.0;
      double double7 = fDistributionImpl0.getInitialDomain(1976.84907245);
      double double8 = fDistributionImpl0.cumulativeProbability((-54.6366314654), 0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1269.4794208, 1269.4794208);
      double double0 = (-1257.6524207445873);
      double double1 = fDistributionImpl0.cumulativeProbability((-1257.6524207445873));
      double double2 = 0.0;
      double double3 = fDistributionImpl0.cumulativeProbability(0.0);
      double double4 = fDistributionImpl0.cumulativeProbability((-1154.0));
      double double5 = fDistributionImpl0.getInitialDomain((-1257.6524207445873));
      double double6 = fDistributionImpl0.getInitialDomain(0.0);
      double double7 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1269.4794208);
      double double8 = fDistributionImpl0.getInitialDomain(1269.4794208);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2643()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(867.825);
      double double1 = fDistributionImpl0.cumulativeProbability(1479.782632116529, 1622.40962849);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(867.825, 0.9949529627920496);
      double double2 = fDistributionImpl1.inverseCumulativeProbability(0.0);
      double double3 = fDistributionImpl1.cumulativeProbability(1479.782632116529);
      double double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double5 = fDistributionImpl1.getDomainLowerBound(1622.40962849);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-1870.1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1502()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double4 = fDistributionImpl0.getInitialDomain(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1421()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1644.225441943277, 1644.225441943277);
      double double0 = fDistributionImpl0.getInitialDomain(1644.225441943277);
      double double1 = fDistributionImpl0.cumulativeProbability(867.825, 867.825);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-971.0225));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1293()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1644.225441943277, 1644.225441943277);
      double double0 = fDistributionImpl0.getInitialDomain(1644.225441943277);
      double double1 = fDistributionImpl0.cumulativeProbability(501.6054292681696, 1644.225441943277);
      double double2 = fDistributionImpl0.cumulativeProbability((-0.075926151961073));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1644.225441943277);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.9811620375308734);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test955()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1644.225441943277, 1644.225441943277);
      double double0 = fDistributionImpl0.getInitialDomain(1644.225441943277);
      double double1 = fDistributionImpl0.cumulativeProbability(501.6054292681696, 1644.225441943277);
      double double2 = fDistributionImpl0.cumulativeProbability((-0.075926151961073));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1644.225441943277);
      double double3 = (-653.969);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-0.075926151961073));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5_dup1()  throws Throwable  {
    try {
      double double0 = 158.9;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(158.9, 158.9);
      double double1 = fDistributionImpl0.getInitialDomain(158.9);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-2082.48902));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3068()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4781.29734021, 4781.29734021);
      double double0 = fDistributionImpl0.cumulativeProbability(4781.29734021, 4781.29734021);
      double double1 = fDistributionImpl0.getInitialDomain(1.999088349706718);
      double double2 = (-1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2593()  throws Throwable  {
    try {
      double double0 = 383.190686;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(383.190686, 57.15623566586292);
      double double1 = fDistributionImpl0.getInitialDomain(57.15623566586292);
      double double2 = 1251.953852;
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(1251.953852, 1251.953852);
      double double3 = 0.9995818783868635;
      fDistributionImpl1.setDenominatorDegreesOfFreedom(0.9995818783868635);
      double double4 = fDistributionImpl0.cumulativeProbability(57.15623566586292, 3856.038);
      double double5 = fDistributionImpl1.cumulativeProbability((-1547.3554));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl1.inverseCumulativeProbability((-1547.3554));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2080()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1509.646771743), Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, Double.NaN);
      fDistributionImpl1.setDenominatorDegreesOfFreedom(Double.NaN);
      double double2 = (-2761.4452236826714);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double4 = fDistributionImpl1.cumulativeProbability((-1509.646771743), (-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-3394.119542882882));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11()  throws Throwable  {
    try {
      double double0 = 1031.1979554968502;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1031.1979554968502, 1031.1979554968502);
      double double1 = fDistributionImpl0.getInitialDomain(1031.1979554968502);
      double double2 = (-1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup4()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2344()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(527.67085, 14.136097974741746);
      double double0 = fDistributionImpl0.getInitialDomain(14.136097974741746);
      double double1 = fDistributionImpl0.cumulativeProbability(2345.77996);
      double double2 = fDistributionImpl0.inverseCumulativeProbability(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(1.7976931348623157E308, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test89_dup1()  throws Throwable  {
    try {
      double double0 = 1371.94586296872;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1371.94586296872, 1371.94586296872);
      double double1 = 1012.0;
      double double2 = fDistributionImpl0.cumulativeProbability(1012.0);
      double double3 = fDistributionImpl0.cumulativeProbability(0.0, 0.0);
      double double4 = fDistributionImpl0.getInitialDomain((-417.56613));
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double6 = 1.0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(1.7976931348623157E308);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13_dup1()  throws Throwable  {
    try {
      double double0 = 2302.7566775839;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2302.7566775839, 2302.7566775839);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1617.3);
      double double1 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double2 = fDistributionImpl0.getInitialDomain(2302.7566775839);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-1465.36056742));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup5()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup6()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test104784()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability(Double.NaN, Double.NaN);
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-429.1659));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test104740()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double2 = (-2569.602718519);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-2169.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7341()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability(Double.NaN, Double.NaN);
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.1026444172410488E-4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11207()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.015752865279061);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1663()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double2 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double3 = fDistributionImpl0.cumulativeProbability(0.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = fDistributionImpl0.getInitialDomain(0.0);
      double double6 = fDistributionImpl0.getInitialDomain((-688.098326));
      double double7 = fDistributionImpl0.getInitialDomain(Double.NaN);
      double double8 = fDistributionImpl0.getInitialDomain(0.0);
      double double9 = fDistributionImpl0.getDomainUpperBound(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-488.2722036686089));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test97()  throws Throwable  {
    try {
      double double0 = 223.76400881051;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(223.76400881051, 743.19369);
      double double1 = fDistributionImpl0.cumulativeProbability(743.19369);
      double double2 = fDistributionImpl0.getInitialDomain(743.19369);
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = 4.7421875;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.002698350008889);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-964.8733544));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, 1560.83966444);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability((-5607.2747374191), (-703.45070514867));
      double double1 = fDistributionImpl0.getInitialDomain((-5607.2747374191));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.5);
      double double2 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getDomainUpperBound(1560.83966444);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2242.59905841181);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(0.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25()  throws Throwable  {
    try {
      double double0 = 3378.6768;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3378.6768, 2036.1566);
      double double1 = 0.0;
      double double2 = fDistributionImpl0.getInitialDomain(0.0);
      double double3 = 389.116167044;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(389.116167044);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = 1396.073700465;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2036.1566);
      double double6 = fDistributionImpl0.cumulativeProbability(0.0, 3378.6768);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1396.073700465);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(14.136097974741746);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup7()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2293()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = (-688.098326);
      double double4 = fDistributionImpl0.getInitialDomain((-688.098326));
      double double5 = 1.7976931348623157E308;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      double double0 = 648.0055763;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(648.0055763, 648.0055763);
      double double1 = fDistributionImpl0.getInitialDomain(648.0055763);
      double double2 = (-133.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(648.0055763, (-133.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test163030()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0E-14, 57.15623566586292);
      double double0 = fDistributionImpl0.cumulativeProbability(3133.094500091);
      double double1 = fDistributionImpl0.cumulativeProbability(1.000000000000005);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      double double2 = fDistributionImpl0.getInitialDomain_original(742.05792);
      double double3 = fDistributionImpl0.getInitialDomain((-1800.9));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-779.7240989020587));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test43()  throws Throwable  {
    try {
      double double0 = 1753.0;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1753.0, 1753.0);
      double double1 = fDistributionImpl0.getInitialDomain(1753.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1753.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1010.0121767354378));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup8()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test451()  throws Throwable  {
    try {
      double double0 = 1344.485143;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1344.485143, 1344.485143);
      double double1 = fDistributionImpl0.getDomainUpperBound((-890.888370539));
      double double2 = fDistributionImpl0.getInitialDomain((-890.888370539));
      double double3 = 0.5;
      double double4 = fDistributionImpl0.getInitialDomain(0.5);
      double double5 = fDistributionImpl0.cumulativeProbability(1.0, 1.7976931348623157E308);
      double double6 = fDistributionImpl0.inverseCumulativeProbability(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-890.888370539));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = 60.92217055;
      double double2 = fDistributionImpl0.getInitialDomain(60.92217055);
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055);
      double double4 = fDistributionImpl0.getInitialDomain(60.92217055);
      double double5 = fDistributionImpl0.getInitialDomain(1.0339430808697525);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-9.837447530487956E-5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17_dup1()  throws Throwable  {
    try {
      double double0 = 2473.01032782;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2473.01032782, 2.1743961811521265E-4);
      double double1 = 5473.03;
      fDistributionImpl0.setNumeratorDegreesOfFreedom(5473.03);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1082.1371301241384);
      double double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double3 = (-1372.7347939339138);
      double double4 = fDistributionImpl0.cumulativeProbability((-1372.7347939339138));
      double double5 = 643.0;
      double double6 = fDistributionImpl0.cumulativeProbability((-5326.120786490073));
      double double7 = fDistributionImpl0.getInitialDomain(0.0);
      double double8 = (-9.837447530487956E-5);
      double double9 = fDistributionImpl0.cumulativeProbability((-9.837447530487956E-5));
      double double10 = fDistributionImpl0.getInitialDomain(2.1743961811521265E-4);
      double double11 = fDistributionImpl0.getInitialDomain((-1.0));
      double double12 = fDistributionImpl0.getInitialDomain(1482.1502);
      double double13 = fDistributionImpl0.cumulativeProbability(643.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2473.01032782);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(643.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup9()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1754()  throws Throwable  {
    try {
      double double0 = 1.0;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0, 1.0);
      double double1 = 1792.9304;
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1792.9304);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1792.9304);
      double double2 = fDistributionImpl0.inverseCumulativeProbability(1.0);
      double double3 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double4 = (-1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test886()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-670.7439));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test37_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1295.66, 1295.66);
      double double0 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double1 = fDistributionImpl0.getInitialDomain(1295.66);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1295.66);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup10()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1956.993583, 1956.993583);
      double double0 = fDistributionImpl0.getInitialDomain(1956.993583);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1956.993583);
      double double1 = fDistributionImpl0.cumulativeProbability(1956.993583, 1956.993583);
      double double2 = 2934.47;
      double double3 = 14.136097974741746;
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = 3079.64;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-2750.62133686));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup11()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4919()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double4 = fDistributionImpl0.getInitialDomain_original(0.0);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double6 = fDistributionImpl0.getInitialDomain_original(1754.6593);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.6280857387113616);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      FDistributionImpl fDistributionImpl1 = null;
      fDistributionImpl1 = new FDistributionImpl((-1.0), 844.595);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test936()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.getInitialDomain_original(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double4 = fDistributionImpl0.getDomainLowerBound((-1747.9472789027484));
      FDistributionImpl fDistributionImpl1 = null;
      fDistributionImpl1 = new FDistributionImpl((-1086.424), 2944.08316);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test437()  throws Throwable  {
    try {
      double double0 = 561.560399;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(561.560399, 561.560399);
      double double1 = 1.0E-15;
      double double2 = 3463.442;
      double double3 = 1.0E-8;
      double double4 = fDistributionImpl0.cumulativeProbability(1.0E-8, 561.560399);
      double double5 = fDistributionImpl0.getInitialDomain(3463.442);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0E-15);
      double double6 = fDistributionImpl0.inverseCumulativeProbability(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability((-298.8450042), (-414.019));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13_dup3()  throws Throwable  {
    try {
      double double0 = 57.15623566586292;
      double double1 = 812.6011965277986;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(57.15623566586292, 812.6011965277986);
      double double2 = Double.POSITIVE_INFINITY;
      double double3 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double4 = 0.0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup12()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86228()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain((-1.0));
      double double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double2 = fDistributionImpl0.cumulativeProbability((-3837.81207));
      double double3 = fDistributionImpl0.cumulativeProbability(447.1);
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double5 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double6 = fDistributionImpl0.getDomainUpperBound(1466.2483818);
      double double7 = fDistributionImpl0.cumulativeProbability((-48.060788743));
      double double8 = fDistributionImpl0.getInitialDomain((-158.19));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(1.0E-8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86130()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain((-1.0));
      double double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN);
      double double2 = fDistributionImpl0.cumulativeProbability((-3837.81207));
      double double3 = fDistributionImpl0.cumulativeProbability(447.1);
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double5 = fDistributionImpl0.getDomainUpperBound(1466.2483818);
      double double6 = fDistributionImpl0.cumulativeProbability(Double.NaN, Double.NaN);
      double double7 = fDistributionImpl0.getInitialDomain_original((-4.61657929873402));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test85836()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(2074.5208935);
      double double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.cumulativeProbability(3662.08514329282, Double.POSITIVE_INFINITY);
      double double4 = fDistributionImpl0.cumulativeProbability(447.1);
      double double5 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double6 = fDistributionImpl0.getDomainUpperBound(0.0);
      double double7 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double8 = fDistributionImpl0.getInitialDomain_original(-0.0);
      double double9 = fDistributionImpl0.cumulativeProbability(Double.NaN);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1478()  throws Throwable  {
    try {
      double double0 = Double.POSITIVE_INFINITY;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double2 = 0.0;
      double double3 = fDistributionImpl0.cumulativeProbability(0.0);
      double double4 = fDistributionImpl0.cumulativeProbability(427.00257895667903);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test587()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.cumulativeProbability(447.1);
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double5 = fDistributionImpl0.cumulativeProbability(0.0);
      double double6 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      double double7 = 0.0;
      double double8 = fDistributionImpl0.getDomainLowerBound(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47()  throws Throwable  {
    try {
      double double0 = 4183.4929675615;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4183.4929675615, 4183.4929675615);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.getInitialDomain(4183.4929675615);
      double double3 = fDistributionImpl0.getInitialDomain((-1863.38301397));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615);
      double double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615);
      double double5 = 0.0;
      double double6 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double7 = fDistributionImpl0.getInitialDomain_original(90.0);
      double double8 = fDistributionImpl0.getInitialDomain(0.0);
      double double9 = fDistributionImpl0.cumulativeProbability(1.0004782980661489);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(4183.4929675615, 1.0004782980661489);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      double double0 = 330.181656666;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(330.181656666, 330.181656666);
      double double1 = fDistributionImpl0.getInitialDomain(1.0E-14);
      double double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double3 = fDistributionImpl0.getInitialDomain_original(330.181656666);
      double double4 = Double.POSITIVE_INFINITY;
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      double double5 = 2086.561;
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2086.561);
      double double6 = fDistributionImpl0.getInitialDomain_original(1.0060941858247594);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7_dup1()  throws Throwable  {
    try {
      double double0 = 1014.06820820573;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1014.06820820573, 1014.06820820573);
      double double1 = 0.0;
      double double2 = fDistributionImpl0.cumulativeProbability(6.283185307179586);
      double double3 = fDistributionImpl0.cumulativeProbability(0.0);
      double double4 = fDistributionImpl0.getInitialDomain(0.0);
      double double5 = fDistributionImpl0.cumulativeProbability(0.0, 0.0);
      double double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup13()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2244()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(98.0387, 98.0387);
      double double0 = fDistributionImpl0.getInitialDomain((-3553.726059951622));
      double double1 = fDistributionImpl0.getInitialDomain((-60.085493396));
      double double2 = fDistributionImpl0.getInitialDomain(98.0387);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(98.0387);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0208249382800891);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0208249382800891);
      double double3 = (-703.031);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-3553.726059951622));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test756()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom((-1778.81244758153));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test456()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(98.0387, 98.0387);
      double double0 = fDistributionImpl0.getInitialDomain((-3553.726059951622));
      double double1 = fDistributionImpl0.getInitialDomain((-60.085493396));
      double double2 = fDistributionImpl0.getInitialDomain(98.0387);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(98.0387);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.5);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(98.0387);
      double double4 = fDistributionImpl0.cumulativeProbability(1.0208249382800891, 1.0208249382800891);
      double double5 = fDistributionImpl0.getInitialDomain_original(98.0387);
      double double6 = fDistributionImpl0.getInitialDomain(1.0208249382800891);
      double double7 = fDistributionImpl0.cumulativeProbability(1.000894508572115, 1546.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.49823859053640607);
      double double8 = fDistributionImpl0.getInitialDomain((-275.0));
      double double9 = (-1914.4779152767385);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(93.3604, (-275.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test241()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3567.070228, 3567.070228);
      double double0 = fDistributionImpl0.getInitialDomain(3567.070228);
      double double1 = fDistributionImpl0.getInitialDomain(1.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0005609987663895);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0E-8);
      double double2 = fDistributionImpl0.cumulativeProbability(410.920723);
      double double3 = 2310.0381;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(2310.0381);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19_dup1()  throws Throwable  {
    try {
      double double0 = 2726.79063;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2726.79063, 2726.79063);
      double double1 = (-3109.72532003436);
      double double2 = fDistributionImpl0.getInitialDomain(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1379.73));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup14()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double2 = fDistributionImpl0.cumulativeProbability(0.0);
      double double3 = fDistributionImpl0.getInitialDomain((-688.098326));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(0.5, (-1919.335982421175));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3413()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971);
      double double1 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double3 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double5 = 1.0;
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double6 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double7 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746);
      double double8 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test414()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = 0.0;
      double double1 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double2 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5);
      double double3 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5);
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double5 = fDistributionImpl0.getInitialDomain(0.0);
      double double6 = fDistributionImpl0.getInitialDomain(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double2 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = fDistributionImpl0.cumulativeProbability(0.0);
      double double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN);
      double double9 = fDistributionImpl0.getInitialDomain(1.0);
      double double10 = fDistributionImpl0.getDomainUpperBound(5190.07654);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2675.88, 2675.88);
      double double0 = fDistributionImpl0.cumulativeProbability(2675.88);
      double double1 = fDistributionImpl0.getInitialDomain((-2143.11600917));
      double double2 = fDistributionImpl0.getInitialDomain_original(1620.394092317719);
      double double3 = fDistributionImpl0.getDomainLowerBound((-267.321635713));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(38.1774941, 38.1774941);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(1.0E-14);
      double double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double3 = (-770.882471581826);
      double double4 = 0.0;
      double double5 = fDistributionImpl0.getInitialDomain(38.1774941);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // lower endpoint must be less than or equal to upper endpoint
      fDistributionImpl0.cumulativeProbability(38.1774941, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test73206()  throws Throwable  {
    try {
      double double0 = 2.0199858666467225;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0199858666467225, 2.0199858666467225);
      double double1 = 1620.7031795447378;
      double double2 = fDistributionImpl0.getInitialDomain(2.0199858666467225);
      double double3 = fDistributionImpl0.cumulativeProbability(1620.7031795447378);
      double double4 = fDistributionImpl0.getInitialDomain_original(0.002802652539816962);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.9996632807878);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      fDistributionImpl0.inverseCumulativeProbability(0.9994215092916391);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1395()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2675.88, 2675.88);
      double double0 = fDistributionImpl0.cumulativeProbability(2675.88);
      double double1 = fDistributionImpl0.getInitialDomain((-2143.11600917));
      double double2 = fDistributionImpl0.getInitialDomain_original(1620.394092317719);
      double double3 = (-2.6190838401581408E-5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability((-2.6190838401581408E-5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2675.88, 2675.88);
      double double0 = fDistributionImpl0.cumulativeProbability(2675.88);
      double double1 = fDistributionImpl0.getInitialDomain((-2143.11600917));
      double double2 = fDistributionImpl0.getInitialDomain_original(1620.394092317719);
      double double3 = fDistributionImpl0.getDomainLowerBound((-267.321635713));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double2 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = fDistributionImpl0.cumulativeProbability(0.0);
      double double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN);
      double double9 = fDistributionImpl0.getInitialDomain(1.0);
      double double10 = fDistributionImpl0.getDomainUpperBound(5190.07654);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5);
      double double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5);
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.getInitialDomain(0.0);
      double double5 = fDistributionImpl0.getInitialDomain(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27_dup3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971);
      double double1 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double3 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double6 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746);
      double double7 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74788()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1668.367853, 212.5039494936544);
      double double0 = fDistributionImpl0.getInitialDomain(1668.367853);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(1571.75129267);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74645()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0655652803390607, 2.0655652803390607);
      double double0 = fDistributionImpl0.cumulativeProbability(981.0);
      double double1 = fDistributionImpl0.cumulativeProbability(981.0);
      double double2 = fDistributionImpl0.getInitialDomain((-2928.880380501803));
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      fDistributionImpl0.inverseCumulativeProbability(0.9991603549519484);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62_dup1()  throws Throwable  {
    try {
      double double0 = 93.6964556054862;
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(93.6964556054862, 93.6964556054862);
      double double1 = fDistributionImpl0.getInitialDomain_original(93.6964556054862);
      double double2 = fDistributionImpl0.getInitialDomain(0.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0218110938617386);
      double double3 = fDistributionImpl0.getInitialDomain(0.0);
      double double4 = fDistributionImpl0.cumulativeProbability(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // p must be between 0.0 and 1.0, inclusive.
      fDistributionImpl0.inverseCumulativeProbability(35.2514860784);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2675.88, 2675.88);
      double double0 = fDistributionImpl0.cumulativeProbability(2675.88);
      double double1 = fDistributionImpl0.getInitialDomain((-2143.11600917));
      double double2 = fDistributionImpl0.getInitialDomain_original(1620.394092317719);
      double double3 = fDistributionImpl0.getDomainLowerBound((-267.321635713));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double2 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double5 = fDistributionImpl0.cumulativeProbability(0.0);
      double double6 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN);
      double double9 = fDistributionImpl0.getInitialDomain(1.0);
      double double10 = fDistributionImpl0.getDomainUpperBound(5190.07654);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33_dup3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getDomainLowerBound(3.399464998481189E-5);
      double double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5);
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.getInitialDomain(0.0);
      double double5 = fDistributionImpl0.getInitialDomain(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setNumeratorDegreesOfFreedom((-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27_dup4()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971);
      double double1 = fDistributionImpl0.getInitialDomain((-3788.030441864));
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double3 = fDistributionImpl0.getDomainLowerBound(0.0);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double6 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746);
      double double7 = fDistributionImpl0.getDomainUpperBound(1.7976931348623157E308);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // degrees of freedom must be positive.
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}