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

public class FailingTests {

public void test148150()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.26967451324401, Double.NaN);
      double double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401);
      double double1 = fDistributionImpl0.getInitialDomain(1.26967451324401);
      double double2 = fDistributionImpl0.getInitialDomain(1.26967451324401);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(1.26967451324401, Double.NaN);
      fDistributionImpl1.setDenominatorDegreesOfFreedom(2.0);
      double double3 = fDistributionImpl0.getDomainUpperBound(318.1221738);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain((-1535.1490552));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test147939()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.26967451324401, Double.NaN);
      double double0 = fDistributionImpl0.getInitialDomain((-2.6190838401581408E-5));
      double double1 = fDistributionImpl0.cumulativeProbability(1.26967451324401);
      double double2 = fDistributionImpl0.getInitialDomain(1.26967451324401);
      double double3 = fDistributionImpl0.cumulativeProbability((-34.3730882212004));
      double double4 = fDistributionImpl0.getInitialDomain(Double.NaN);
      double double5 = fDistributionImpl0.getInitialDomain(1.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.9459751485683414);
      double double6 = fDistributionImpl0.getDomainUpperBound(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62298()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.26967451324401, Double.NaN);
      double double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401);
      double double1 = fDistributionImpl0.getInitialDomain(1.26967451324401);
      double double2 = fDistributionImpl0.cumulativeProbability((-34.3730882212004));
      double double3 = fDistributionImpl0.getInitialDomain(1.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.9459751485683414);
      double double4 = fDistributionImpl0.getDomainUpperBound(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test147732()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test472()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1171.9404472899816, 1171.9404472899816);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      double double0 = fDistributionImpl0.cumulativeProbability(2.0, 1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0);
      double double1 = fDistributionImpl0.cumulativeProbability((-1.643181065367639E-4), 1171.9404472899816);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-0.7103614220669363));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.1743961811521265E-4, 2.1743961811521265E-4);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.1743961811521265E-4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(470.6511871175);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test91448()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4391.9311519214, 4391.9311519214);
      double double0 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double2 = fDistributionImpl0.getDomainLowerBound(2.0);
      double double3 = fDistributionImpl0.cumulativeProbability(0.0);
      double double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 765.77528);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-610.7222537184));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test91400()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4391.9311519214, 4391.9311519214);
      double double0 = fDistributionImpl0.getInitialDomain((-181.256873429053));
      double double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214);
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214);
      double double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(1.0);
      double double5 = fDistributionImpl0.getDomainLowerBound((-2260.7923553));
      double double6 = fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(765.77528, 1.5);
      double double8 = fDistributionImpl1.cumulativeProbability(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test91223()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(4391.9311519214, 4391.9311519214);
      double double0 = fDistributionImpl0.getInitialDomain((-181.256873429053));
      double double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214);
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214);
      double double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double4 = fDistributionImpl0.inverseCumulativeProbability(1.0);
      double double5 = fDistributionImpl0.getDomainLowerBound((-2260.7923553));
      double double6 = fDistributionImpl0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(765.77528, 1.5);
      double double8 = fDistributionImpl1.cumulativeProbability(1.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5355()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61987()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.5711548559516164);
      double double1 = fDistributionImpl0.getInitialDomain(0.5711548559516164);
      double double2 = fDistributionImpl0.cumulativeProbability(1.9870253696234064);
      double double3 = fDistributionImpl0.getInitialDomain((-2121.444872398756));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double4 = fDistributionImpl0.cumulativeProbability(Double.NaN, (-2121.444872398756));
      double double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double6 = fDistributionImpl0.getInitialDomain(0.7274786305748896);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 1.7976931348623157E308);
      double double9 = fDistributionImpl1.getInitialDomain(431.45721946906485);
      double double10 = fDistributionImpl1.cumulativeProbability(502.512);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(1.7976931348623157E308);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61421()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, Double.NaN);
      double double2 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(Double.NaN, Double.NaN);
      double double3 = fDistributionImpl2.getInitialDomain(Double.NaN);
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double5 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.0868818559422591E-4);
      double double6 = fDistributionImpl0.getInitialDomain(Double.NaN);
      FDistributionImpl fDistributionImpl3 = new FDistributionImpl(3111.4600028248624, 1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl3.getInitialDomain((-2090.356853));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test61411()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756));
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(2.0008322323454224, 2.0008322323454224);
      fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756));
      double double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896);
      double double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(1.7976931348623157E308, 0.3333333333333333);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(0.7274786305748896);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7250()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756));
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(2.0008322323454224, 2.0008322323454224);
      fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756));
      double double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896);
      double double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double7 = fDistributionImpl1.cumulativeProbability(4.652362892704858E-5);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(Double.NaN, 1.7976931348623157E308);
      double double8 = fDistributionImpl2.getInitialDomain(431.45721946906485);
      double double9 = fDistributionImpl2.cumulativeProbability(502.512);
      FDistributionImpl fDistributionImpl3 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl3.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6733()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.5711548559516164);
      double double1 = fDistributionImpl0.getInitialDomain(0.5711548559516164);
      double double2 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5);
      double double3 = fDistributionImpl0.getInitialDomain((-2121.444872398756));
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double4 = fDistributionImpl0.cumulativeProbability(Double.NaN, (-2121.444872398756));
      double double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      double double6 = fDistributionImpl0.getInitialDomain(0.7274786305748896);
      double double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double8 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 1.7976931348623157E308);
      double double9 = fDistributionImpl1.getInitialDomain(431.45721946906485);
      double double10 = fDistributionImpl1.cumulativeProbability(502.512);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(1.7976931348623157E308);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6140()  throws Throwable  {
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
      double double7 = fDistributionImpl1.cumulativeProbability(0.7274786305748896);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(296.52536912721973);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3736()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-2121.444872398756));
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(2.0008322323454224, 2.0008322323454224);
      fDistributionImpl1.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      double double3 = fDistributionImpl1.cumulativeProbability(Double.NaN, (-2121.444872398756));
      double double4 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl1.getInitialDomain(0.7274786305748896);
      double double6 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(1410.70887891, 1.7976931348623157E308);
      double double7 = fDistributionImpl2.getInitialDomain(431.45721946906485);
      double double8 = fDistributionImpl2.cumulativeProbability(502.512);
      FDistributionImpl fDistributionImpl3 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl3.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test807()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability(2156.056968249638);
      double double1 = fDistributionImpl0.cumulativeProbability(0.9995364053825563, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-2555.3781643416237));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2145()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability((-1.0));
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.getInitialDomain((-688.098326));
      double double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double4 = fDistributionImpl0.cumulativeProbability(Double.NaN);
      double double5 = fDistributionImpl0.getInitialDomain_original(2.0);
      double double6 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test95()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.9999999999999971, 0.9999999999999971);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.1743961811521265E-4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1267()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-0.3333333333333333));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2379.747);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test431()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.NaN, 0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1901()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(562.2214565915854);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test147()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0, 1.0);
      double double0 = fDistributionImpl0.getInitialDomain_original(1.0);
      double double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double2 = fDistributionImpl0.cumulativeProbability(2789.0);
      double double3 = fDistributionImpl0.cumulativeProbability(0.0, 315.8837778710433);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 0.5);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.5);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(0.5);
      double double0 = fDistributionImpl0.cumulativeProbability(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability(2.0, Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3427.96788031, 3427.96788031);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double1 = fDistributionImpl0.getInitialDomain(3427.96788031);
      double double2 = fDistributionImpl0.getInitialDomain(1.0);
      double double3 = fDistributionImpl0.getInitialDomain_original(0.0);
      double double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0005837766347707);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6709()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain((-0.5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5375()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 2.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(384.84683263);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4847()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(384.84683263);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9068()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.getInitialDomain(1.7976931348623157E308);
      double double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, 1.9036129162332636);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4772()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain((-158.06722086545));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test122402()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1511.334442130374, 1511.334442130374);
      double double0 = fDistributionImpl0.cumulativeProbability(1511.334442130374, 1511.334442130374);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0);
      double double2 = fDistributionImpl0.cumulativeProbability(1511.334442130374, 1511.334442130374);
      double double3 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      double double4 = fDistributionImpl0.cumulativeProbability((-202.67), (-202.67));
      double double5 = fDistributionImpl0.getInitialDomain(1511.334442130374);
      double double6 = fDistributionImpl0.cumulativeProbability(2940.287746825);
      double double7 = fDistributionImpl0.cumulativeProbability((-1551.7982334267035), (-1551.7982334267035));
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      double double8 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0013250873657777);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test119327()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1511.4182294747964, 1511.4182294747964);
      double double0 = fDistributionImpl0.cumulativeProbability(1511.4182294747964, 1511.4182294747964);
      double double1 = fDistributionImpl0.cumulativeProbability(1511.4182294747964, 1511.4182294747964);
      double double2 = fDistributionImpl0.cumulativeProbability((-202.67), (-202.67));
      double double3 = fDistributionImpl0.getInitialDomain(1511.4182294747964);
      double double4 = fDistributionImpl0.cumulativeProbability(2940.287746825);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0);
      double double5 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(1.0013250138105831);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-2910.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test122229()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test94()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 0.5);
      double double0 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-1926.55));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3.399464998481189E-5, 3.399464998481189E-5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-4564.63077));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-9.837447530487956E-5));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1217()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1786.23592909689, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability((-3924.5906682269), 1.0893792763757495);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.39952356722366367);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0E-14, 1.0E-14);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0E-14);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0E-14);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.0E-14);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test71()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1908.0, 1.0);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1341()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3.6899182659531625E-6, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability(1472.81188181664);
      double double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom();
      double double2 = fDistributionImpl0.inverseCumulativeProbability(0.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(587.8350466);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0E-8, 1.0E-8);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-465.646738844876));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2847.95312, 2847.95312);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2847.95312);
      double double0 = fDistributionImpl0.cumulativeProbability(2847.95312, 2847.95312);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2847.95312);
      double double1 = fDistributionImpl0.getInitialDomain(2847.95312);
      double double2 = fDistributionImpl0.cumulativeProbability(1.000702752264591);
      double double3 = fDistributionImpl0.getInitialDomain(2847.95312);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(1.000702752264591);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(3.399464998481189E-5);
      double double4 = fDistributionImpl0.getDomainUpperBound(1270.6);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-1481.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2433()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0E-8, 1.0E-8);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.0E-8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4079()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-1635.4664566));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.0E-6, 1.0E-6);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.0E-6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test65()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0);
      double double1 = fDistributionImpl0.cumulativeProbability(0.0, 0.0);
      double double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308);
      double double3 = fDistributionImpl0.cumulativeProbability(158.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(3.399464998481189E-5, 3.399464998481189E-5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1964()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(1.5, 1.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test738()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 1.580887032249125E-4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(1.0E-8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test478()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(201.052854944, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66423()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57885()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23700()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(Double.NaN, 2.0);
      double double2 = fDistributionImpl1.getInitialDomain_original((-1.643181065367639E-4));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22492()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      fDistributionImpl1.setNumeratorDegreesOfFreedom(0.2);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20677()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-3331.311499978176));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62104()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test71499()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test440()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      double double0 = fDistributionImpl0.cumulativeProbability((-1.643181065367639E-4));
      double double1 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      double double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.5, 0.5);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain((-1405.624176189074));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1166()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.9999999999999971, 0.9999999999999971);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(0.9999999999999971);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test73903()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(Double.NaN, Double.NaN);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(1016.574598, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain((-429.7792));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72478()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72138()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(2886.935083152352, 2.0);
      double double1 = fDistributionImpl0.cumulativeProbability(1.0E-14);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.NaN);
      double double2 = fDistributionImpl0.getInitialDomain(789.7);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl1.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup15()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test69644()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup16()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup1()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76195()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(268.0915519011792);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test73063()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21_dup3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup17()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup2()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test91226()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.getInitialDomain(1.0);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90757()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test89751()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability(0.0, 0.0);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test73646()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup18()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup3()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test69049()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl0.cumulativeProbability((-59.59796035547549), 2.0655652803390607);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test65206()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup19()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup4()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70251()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup20()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup5()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72883()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21_dup4()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup21()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(1327.9452379162);
      fDistributionImpl0.setDenominatorDegreesOfFreedom(2.0);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      FDistributionImpl fDistributionImpl2 = new FDistributionImpl(2886.935083152352, 2.0);
      fDistributionImpl2.setNumeratorDegreesOfFreedom(2886.935083152352);
      double double2 = fDistributionImpl1.getInitialDomain(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl2.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24_dup6()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(2.0, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(2.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test69332()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      fDistributionImpl0.setNumeratorDegreesOfFreedom(2.256944350557676);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test69146()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      fDistributionImpl1.setNumeratorDegreesOfFreedom(204.5039494936544);
      double double0 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test69093()  throws Throwable  {
    try {
      FDistributionImpl fDistributionImpl0 = new FDistributionImpl(0.2, 0.2);
      double double0 = fDistributionImpl0.cumulativeProbability(858.7511596102);
      FDistributionImpl fDistributionImpl1 = new FDistributionImpl(0.2, Double.POSITIVE_INFINITY);
      double double1 = fDistributionImpl1.inverseCumulativeProbability(0.2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistributionImpl0.getInitialDomain(Double.NaN);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}