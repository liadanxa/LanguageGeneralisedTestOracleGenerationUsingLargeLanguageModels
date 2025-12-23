// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.stream.DoubleStream;
import java.util.stream.LongStream;
import org.apache.commons.math3.distribution.AbstractRealDistribution;
import org.apache.commons.math3.distribution.FDistribution;
import org.apache.commons.math3.random.ISAACRandom;
import org.apache.commons.math3.random.JDKRandomGenerator;
import org.apache.commons.math3.random.MersenneTwister;
import org.apache.commons.math3.random.RandomGenerator;
import org.apache.commons.math3.random.Well1024a;
import org.apache.commons.math3.random.Well19937a;
import org.apache.commons.math3.random.Well19937c;
import org.apache.commons.math3.random.Well44497a;
import org.apache.commons.math3.random.Well44497b;
import org.apache.commons.math3.random.Well512a;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test1598()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1894.7975995739062, 326.5817889);
      double double0 = fDistribution0.cumulativeProbability(6.652077344634508);
      fDistribution0.reseedRandomGenerator((-3446L));
      double double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double2 = fDistribution0.density((-106.19685041163));
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.cumulativeProbability(1.0);
      fDistribution0.reseedRandomGenerator((-37L));
      Well19937c well19937c0 = new Well19937c();
      FDistribution fDistribution1 = new FDistribution(well19937c0, 1667.8, 4096.0, 15302.330627222527);
      double double5 = fDistribution1.cumulativeProbability(1.0E-6);
      double double6 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double7 = fDistribution1.getSolverAbsoluteAccuracy();
      FDistribution fDistribution2 = new FDistribution(Double.NaN, 1894.7975995739062, 14.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution2.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3069()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1920.0, 2.800552834259E-8);
      fDistribution0.reseedRandomGenerator(1059L);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1059L);
      double double2 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator(4577762542105553359L);
      double double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2839()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1920.0, 2.800552834259E-8);
      fDistribution0.reseedRandomGenerator(1059L);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1059L);
      fDistribution0.reseedRandomGenerator(4577762542105553359L);
      double double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      fDistribution0.reseedRandomGenerator(1059L);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test985()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1920.0, 2.800552834259E-8);
      fDistribution0.reseedRandomGenerator(1059L);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1059L);
      fDistribution0.reseedRandomGenerator(4577762542105553359L);
      double double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1205.812593154211, 1205.812593154211, 1205.812593154211);
      double double0 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(0.5, 0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1010()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2.4129724502563477, 2.4129724502563477);
      double double0 = fDistribution0.density(2029.917524079224);
      double double1 = fDistribution0.cumulativeProbability((double) 1);
      fDistribution0.reseedRandomGenerator((-3183605296591799669L));
      fDistribution0.reseedRandomGenerator((-3183605296591799669L));
      double[] doubleArray0 = fDistribution0.sample(1);
      double double2 = fDistribution0.density_original(2.4129724502563477);
      double double3 = fDistribution0.density_original((-1229.46));
      double double4 = fDistribution0.cumulativeProbability(2.4129724502563477);
      double double5 = fDistribution0.density((-9223372036854775808L));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(7.515630833946181E-8, 7.515630833946181E-8, 1087.9496);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density(7.515630833946181E-8);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3114()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4.0, 4.0);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(4.0);
      double double2 = fDistribution0.cumulativeProbability(4.0);
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.calculateNumericalVariance();
      fDistribution0.reseedRandomGenerator((-1961L));
      double double7 = fDistribution0.density(306.06);
      double double8 = fDistribution0.inverseCumulativeProbability(0.0);
      double double9 = fDistribution0.density_original(0.0);
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double10 = fDistribution0.sample();
      double double11 = fDistribution0.getDenominatorDegreesOfFreedom();
      boolean boolean1 = fDistribution0.isSupportConnected();
      boolean boolean2 = fDistribution0.isSupportUpperBoundInclusive();
      double double12 = fDistribution0.sample();
      double double13 = fDistribution0.calculateNumericalVariance();
      double double14 = fDistribution0.density_original(0.0);
      double double15 = fDistribution0.sample();
      double double16 = fDistribution0.cumulativeProbability(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2280()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.7636451721191406, 1.7636451721191406, 1.7636451721191406);
      double double0 = fDistribution0.density_original(1.7636451721191406);
      double double1 = fDistribution0.density_original(1.7636451721191406);
      double double2 = fDistribution0.density(1.7636451721191406);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.density(1.7636451721191406);
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.density(0.12225098013270431);
      double double7 = fDistribution0.density(Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2800()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4.0, 4.0);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(4.0);
      double double2 = fDistribution0.cumulativeProbability(4.0);
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.calculateNumericalVariance();
      fDistribution0.reseedRandomGenerator((-1961L));
      double double7 = fDistribution0.density(306.06);
      double double8 = fDistribution0.inverseCumulativeProbability(0.0);
      double double9 = fDistribution0.density_original(0.0);
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double10 = fDistribution0.sample();
      double double11 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double12 = fDistribution0.density(584.0);
      double double13 = fDistribution0.density(Double.NaN);
      double double14 = fDistribution0.getSolverAbsoluteAccuracy();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3341()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1316.275325, 1.6960809230804443, (-1924.0));
      fDistribution0.reseedRandomGenerator((-2454L));
      double double0 = fDistribution0.getNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double1 = fDistribution0.getNumericalVariance();
      double double2 = fDistribution0.density((-2454L));
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      double double3 = fDistribution0.probability(Double.NaN, Double.POSITIVE_INFINITY);
      double double4 = fDistribution0.density_original(Double.NaN);
      double double5 = fDistribution0.density(1.6960809230804443);
      double double6 = fDistribution0.cumulativeProbability(1.6960809230804443);
      double double7 = fDistribution0.cumulativeProbability((-7.861419797923639E-8));
      double double8 = fDistribution0.density((-1924.0));
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2686()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1316.275325, 1.6960809230804443, (-1924.0));
      fDistribution0.reseedRandomGenerator((-2454L));
      double double0 = fDistribution0.getNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double1 = fDistribution0.getNumericalVariance();
      double double2 = fDistribution0.density((-2454L));
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      double double3 = fDistribution0.density_original(Double.NaN);
      double double4 = fDistribution0.density(1.6960809230804443);
      double double5 = fDistribution0.cumulativeProbability(1.6960809230804443);
      double double6 = fDistribution0.cumulativeProbability((-7.861419797923639E-8));
      double double7 = fDistribution0.density((-1924.0));
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2568()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1946.49111036, 4685.9196004);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.getSupportLowerBound();
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.cumulativeProbability(1946.49111036);
      double double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double6 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2171()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1946.49111036, 4685.9196004);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.sample();
      double double3 = fDistribution0.getSupportLowerBound();
      double double4 = fDistribution0.sample();
      double double5 = fDistribution0.cumulativeProbability(1946.49111036);
      double double6 = fDistribution0.getNumericalVariance();
      double double7 = fDistribution0.inverseCumulativeProbability(0.0);
      double double8 = fDistribution0.density_original(1627.0);
      double double9 = fDistribution0.getDenominatorDegreesOfFreedom();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double10 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      fDistribution0.reseedRandomGenerator(156L);
      double double11 = fDistribution0.density_original(4685.9196004);
      double double12 = fDistribution0.density_original(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3415()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1946.49111036, 4685.9196004);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.getSupportLowerBound();
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.cumulativeProbability(1946.49111036);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.7636451721191406, 1.7636451721191406, 1.7636451721191406);
      double double0 = fDistribution0.density_original(1.7636451721191406);
      double double1 = fDistribution0.density_original(1.7636451721191406);
      double double2 = fDistribution0.density(1.7636451721191406);
      double double3 = fDistribution0.density(1.7636451721191406);
      double double4 = fDistribution0.getNumericalVariance();
      double double5 = fDistribution0.density(Double.NaN);
      fDistribution0.reseedRandomGenerator((-1121L));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test898()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(627.1265751259, 627.1265751259);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.cumulativeProbability(627.1265751259);
      fDistribution0.reseedRandomGenerator(0L);
      fDistribution0.reseedRandomGenerator(2466L);
      double double2 = fDistribution0.probability(0.0, 627.1265751259);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.density(1969.097192699182);
      fDistribution0.reseedRandomGenerator(1863L);
      fDistribution0.reseedRandomGenerator(1863L);
      double double5 = fDistribution0.density_original((-930.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test533()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1346.0, 1346.0);
      double double0 = fDistribution0.probability(1346.0, 1346.0);
      double double1 = fDistribution0.density_original(0.0);
      double double2 = fDistribution0.probability((-3171.6162834599), 6.319146317890346E-8);
      fDistribution0.reseedRandomGenerator(1932L);
      double double3 = fDistribution0.density(1932L);
      fDistribution0.reseedRandomGenerator(0L);
      double double4 = fDistribution0.density_original((-303.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test583()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1346.0, 1346.0);
      double double0 = fDistribution0.probability(1346.0, 1346.0);
      double double1 = fDistribution0.density_original(0.0);
      double double2 = fDistribution0.probability((-3171.6162834599), 6.319146317890346E-8);
      fDistribution0.reseedRandomGenerator(1932L);
      fDistribution0.reseedRandomGenerator((-1L));
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.density_original(1300L);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test100()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(54.3132426, 0.5, 0.5);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density(1.3438240331106108E-153);
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.cumulativeProbability(0.5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(627.1265751259, 627.1265751259);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.cumulativeProbability(627.1265751259);
      fDistribution0.reseedRandomGenerator(0L);
      fDistribution0.reseedRandomGenerator(2466L);
      double double2 = fDistribution0.probability(0.0, 627.1265751259);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.density(1969.097192699182);
      fDistribution0.reseedRandomGenerator(1863L);
      double double5 = fDistribution0.density_original((-930.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test604()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a();
      int int0 = well44497a0.nextInt();
      well44497a0.setSeed((-889L));
      FDistribution fDistribution0 = new FDistribution(well44497a0, 119.116, 1763.6638896548427, 0.5478278398513794);
      long long0 = well44497a0.nextLong();
      double double0 = fDistribution0.getSupportLowerBound();
      double double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double2 = fDistribution0.density_original(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Well44497a well44497a0 = new Well44497a(1);
      int int0 = well44497a0.nextInt();
      well44497a0.setSeed((-889L));
      FDistribution fDistribution0 = new FDistribution(well44497a0, 119.116, 1763.6638896548427, 0.5478278398513794);
      long long0 = well44497a0.nextLong();
      double double0 = fDistribution0.getSupportLowerBound();
      double double1 = well44497a0.nextGaussian();
      double double2 = fDistribution0.density_original(2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2075()  throws Throwable  {
    try {
      Well19937c well19937c0 = new Well19937c();
      FDistribution fDistribution0 = new FDistribution(well19937c0, 2.2557363510131836, 2.2557363510131836, 0.0);
      double double0 = fDistribution0.cumulativeProbability(2.2557363510131836);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86()  throws Throwable  {
    try {
      Well19937c well19937c0 = new Well19937c();
      boolean boolean0 = well19937c0.nextBoolean();
      FDistribution fDistribution0 = new FDistribution(well19937c0, 2.2557363510131836, 2.2557363510131836, 0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1914()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2774.411269708242, 2774.411269708242);
      double double0 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1085()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a(0);
      FDistribution fDistribution0 = new FDistribution(well1024a0, 767.586182422314, 767.586182422314, 0.0);
      int int0 = well1024a0.nextInt();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test270()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1309.39, 1309.39);
      double double0 = fDistribution0.density(1309.39);
      double double1 = fDistribution0.sample();
      Well1024a well1024a0 = new Well1024a();
      double double2 = well1024a0.nextGaussian();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86_dup1()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a(0);
      FDistribution fDistribution0 = new FDistribution(well1024a0, 786.8, 786.8, 0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1453()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4521.8311109, 4521.8311109);
      double double0 = fDistribution0.density_original(4521.8311109);
      fDistribution0.reseedRandomGenerator(1812433242L);
      double double1 = fDistribution0.inverseCumulativeProbability(1.0E-9);
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.density(4521.8311109);
      double double5 = fDistribution0.cumulativeProbability(0.9972378635396516);
      double double6 = fDistribution0.density_original(Double.NaN);
      double double7 = fDistribution0.getNumericalVariance();
      double double8 = fDistribution0.getSolverAbsoluteAccuracy();
      double double9 = fDistribution0.getSupportLowerBound();
      double double10 = fDistribution0.getSupportLowerBound();
      double double11 = fDistribution0.density_original(1812433242L);
      double double12 = fDistribution0.getSolverAbsoluteAccuracy();
      double double13 = fDistribution0.getSupportLowerBound();
      double double14 = fDistribution0.calculateNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1201()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3.9039430048314956, 3.9039430048314956, 3.9039430048314956);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.density(Double.NaN);
      double double2 = fDistribution0.density_original(3.9039430048314956);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.probability(1.0E-9, 374.9349);
      double double5 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator((-4964L));
      double double6 = fDistribution0.getNumericalVariance();
      double double7 = fDistribution0.cumulativeProbability(2.50909423828125);
      double double8 = fDistribution0.density(1870.4136524);
      double double9 = fDistribution0.getNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double10 = fDistribution0.density_original(2.50909423828125);
      double double11 = fDistribution0.density(0.999973358391481);
      double double12 = fDistribution0.density_original((-441.7109382625403));
      double double13 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6223()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2682.66, 2682.66, 0.0);
      double double0 = fDistribution0.cumulativeProbability(0.678628327046453);
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.density(0.678628327046453);
      FDistribution fDistribution1 = new FDistribution(1.0E-9, 0.001494955545982591, 7.04484738199541E-24);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2225()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2682.66, 2682.66, 0.0);
      double double0 = fDistribution0.cumulativeProbability(0.678628327046453);
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.density_original(1675.240635);
      double double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double4 = fDistribution0.sample();
      double double5 = fDistribution0.getNumericalVariance();
      fDistribution0.reseedRandomGenerator(2808L);
      double double6 = fDistribution0.getSupportUpperBound();
      double double7 = fDistribution0.getSupportLowerBound();
      double double8 = fDistribution0.density(0.001494955545982591);
      double double9 = fDistribution0.getNumericalMean();
      double double10 = fDistribution0.probability((-1604.25089881), 0.2035738991869726);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5603()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1328.008, 1328.008, 1328.008);
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double0 = fDistribution0.density(1328.008);
      double double1 = fDistribution0.sample();
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2682.66, 2682.66, 0.0);
      double double0 = fDistribution0.cumulativeProbability(0.0);
      double double1 = fDistribution0.cumulativeProbability(4.0);
      double double2 = fDistribution0.density(1675.240635);
      double double3 = fDistribution0.cumulativeProbability(1675.240635);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3465()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2682.66, 2682.66, 0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a();
      FDistribution fDistribution0 = new FDistribution(well1024a0, 4277.031748517811, 4277.031748517811, 4277.031748517811);
      double double0 = fDistribution0.density(1408.5966553133);
      long long0 = well1024a0.nextLong();
      double double1 = well1024a0.nextGaussian();
      int int0 = well1024a0.nextInt();
      double double2 = fDistribution0.density_original(0.022212404757738113);
      double double3 = fDistribution0.density_original(4277.031748517811);
      double double4 = fDistribution0.calculateNumericalVariance();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double7 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test463()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.021716833114624, 1.021716833114624, (-1914.15));
      double double0 = fDistribution0.density(1.021716833114624);
      double double1 = fDistribution0.probability((-1914.15), 1321.35);
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double2 = fDistribution0.density(0.15809512720988733);
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.getNumericalVariance();
      double double5 = fDistribution0.cumulativeProbability(0.0);
      double double6 = fDistribution0.cumulativeProbability(1321.35);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test484()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1999.7, 1999.7, 1999.7);
      double double0 = fDistribution0.density((-9.374695893307895E158));
      double double1 = fDistribution0.density(300.7);
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.probability(0.0, 0.0);
      double double4 = fDistribution0.cumulativeProbability(0.0);
      fDistribution0.reseedRandomGenerator(717L);
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double5 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1999.7, 1999.7, 1999.7);
      double double0 = fDistribution0.density((-9.374695893307895E158));
      double double1 = fDistribution0.density(300.7);
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.probability(0.0, 0.0);
      double double4 = fDistribution0.cumulativeProbability(0.0);
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double5 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(0.48430514335632324, 0.48430514335632324);
      double double0 = fDistribution0.probability(0.48430514335632324, 0.48430514335632324);
      double double1 = fDistribution0.density_original(738.77);
      double double2 = fDistribution0.sample();
      double double3 = fDistribution0.getSolverAbsoluteAccuracy();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4746()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.inverseCumulativeProbability(0.0);
      double double2 = fDistribution0.probability(0.0, 0.0);
      double double3 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double4 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.density(0.0030798934611478436);
      FDistribution fDistribution1 = new FDistribution(1.0E-6, 1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5039()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = fDistribution0.density(1305.73626872205);
      double double2 = fDistribution0.inverseCumulativeProbability(0.0);
      double double3 = fDistribution0.probability(0.0, 0.0);
      double double4 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double6 = fDistribution0.probability(1.0E-6, 1.0722227359663754);
      double double7 = fDistribution0.density(1.0);
      double double8 = fDistribution0.sample();
      FDistribution fDistribution1 = new FDistribution(1.0744299933949186, 1305.73626872205, 1.3512416240965817);
      FDistribution fDistribution2 = new FDistribution(0.5, 0.0797421783208847, 1.0744299933949186);
      double double9 = fDistribution0.sample();
      double double10 = fDistribution1.sample();
      boolean boolean0 = fDistribution2.isSupportLowerBoundInclusive();
      double double11 = fDistribution1.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4643()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = fDistribution0.density(1305.73626872205);
      double double2 = fDistribution0.inverseCumulativeProbability(0.0);
      double double3 = fDistribution0.probability(0.0, 0.0);
      double double4 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double6 = fDistribution0.probability(1.0E-6, 1.0722227359663754);
      double double7 = fDistribution0.density(1.0);
      double double8 = fDistribution0.sample();
      FDistribution fDistribution1 = new FDistribution(1.0744299933949186, 1305.73626872205, 1.3512416240965817);
      FDistribution fDistribution2 = new FDistribution(0.5, 0.0797421783208847, 1.0744299933949186);
      double double9 = fDistribution1.sample();
      boolean boolean0 = fDistribution2.isSupportLowerBoundInclusive();
      double double10 = fDistribution1.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4562()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.density((-1.0));
      double double2 = fDistribution0.probability(0.0, 0.0);
      double double3 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY);
      double double5 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double6 = fDistribution0.getNumericalVariance();
      double double7 = fDistribution0.density(1305.73626872205);
      double double8 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double9 = fDistribution0.cumulativeProbability((-91.206310623));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3807()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = fDistribution0.inverseCumulativeProbability(0.0);
      double double2 = fDistribution0.probability(0.0, 0.0);
      double double3 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double4 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.getSolverAbsoluteAccuracy();
      double double7 = fDistribution0.sample();
      double double8 = fDistribution0.density_original(0.0);
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      double double9 = fDistribution0.cumulativeProbability(1.018321747921858);
      Well1024a well1024a0 = new Well1024a((long) 1842);
      long long0 = well1024a0.nextLong();
      well1024a0.setSeed(2771L);
      double double10 = fDistribution0.getSupportLowerBound();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      FDistribution fDistribution1 = new FDistribution(1.027327241850494E16, 1.018321747921858, 1.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3330()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(0.5238267183303833, 0.5238267183303833);
      double double0 = fDistribution0.inverseCumulativeProbability(0.5238267183303833);
      double double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double2 = fDistribution0.cumulativeProbability(0.5238267183303833);
      Well512a well512a0 = new Well512a();
      double double3 = fDistribution0.cumulativeProbability((-2131.0));
      double double4 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.density((-2131.0));
      Well1024a well1024a0 = new Well1024a();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test391()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1305.73626872205, 1305.73626872205);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.inverseCumulativeProbability(0.0);
      double double2 = fDistribution0.probability(0.0, 0.0);
      double double3 = fDistribution0.cumulativeProbability(1305.73626872205);
      double double4 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.getSolverAbsoluteAccuracy();
      double double7 = fDistribution0.sample();
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      double double8 = fDistribution0.cumulativeProbability(0.0);
      Well1024a well1024a0 = new Well1024a(1216L);
      well1024a0.setSeed((long) 1842);
      double double9 = fDistribution0.getSupportLowerBound();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test462()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.3064749115929298E-8, 1.3064749115929298E-8, 0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1560()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1883.2657551906798, 1883.2657551906798, 1883.2657551906798);
      double double0 = fDistribution0.density(1883.2657551906798);
      double double1 = fDistribution0.density(690.13757277084);
      double double2 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double3 = fDistribution0.getSupportUpperBound();
      double double4 = fDistribution0.getNumericalMean();
      double double5 = fDistribution0.density_original((-1241.7898));
      double double6 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportConnected();
      double double7 = fDistribution0.calculateNumericalVariance();
      double double8 = fDistribution0.getSupportUpperBound();
      double double9 = fDistribution0.density(3756.937890650977);
      double double10 = fDistribution0.cumulativeProbability(0.0021318863143639437);
      FDistribution fDistribution1 = new FDistribution(1707.2, 1.1416431795388065);
      boolean boolean2 = fDistribution1.isSupportLowerBoundInclusive();
      double double11 = fDistribution1.cumulativeProbability(0.0);
      double double12 = fDistribution1.density_original(Double.POSITIVE_INFINITY);
      double double13 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double14 = fDistribution1.getNumeratorDegreesOfFreedom();
      double double15 = fDistribution1.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1666()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = fDistribution0.density(690.13757277084);
      double double2 = fDistribution0.density_original(2.3414841777613345E-218);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.probability((-4720.0), (-4720.0));
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.getNumericalMean();
      double double7 = fDistribution0.density(0.7170437078328349);
      double double8 = fDistribution0.cumulativeProbability(6.645882639165159E-11);
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double9 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double10 = fDistribution0.density_original(7.924242330665303E89);
      double double11 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double12 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double13 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportConnected();
      double double14 = fDistribution0.getSolverAbsoluteAccuracy();
      double double15 = fDistribution0.getDenominatorDegreesOfFreedom();
      FDistribution fDistribution1 = new FDistribution(1.1416431795388065, 2392.1058);
      double double16 = fDistribution1.getNumericalMean();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1502()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607);
      double double0 = fDistribution0.density(1883.2657551906798);
      double double1 = fDistribution0.density(690.13757277084);
      double double2 = fDistribution0.probability(0.0, 690.13757277084);
      double double3 = fDistribution0.density_original(2.3414841777613345E-218);
      double double4 = fDistribution0.sample();
      double double5 = fDistribution0.density(1.0752866286265943);
      double double6 = fDistribution0.probability((-4720.0), (-4720.0));
      double double7 = fDistribution0.getSupportLowerBound();
      double double8 = fDistribution0.getNumericalMean();
      double double9 = fDistribution0.density(1.0480012038435937);
      double double10 = fDistribution0.cumulativeProbability(4.922695614571428);
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double11 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double12 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double13 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportConnected();
      double double14 = fDistribution0.getSolverAbsoluteAccuracy();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1378()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double1 = fDistribution0.density(690.13757277084);
      double double2 = fDistribution0.density_original(2.3414841777613345E-218);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.probability((-4720.0), (-4720.0));
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.getNumericalMean();
      double double7 = fDistribution0.density(0.7170437078328349);
      double double8 = fDistribution0.cumulativeProbability(6.645882639165159E-11);
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double9 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double10 = fDistribution0.density_original(7.924242330665303E89);
      double double11 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double12 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double13 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportConnected();
      double double14 = fDistribution0.getSolverAbsoluteAccuracy();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      boolean boolean3 = fDistribution0.isSupportLowerBoundInclusive();
      double double15 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test272_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607);
      double double0 = fDistribution0.density(1883.2657551906798);
      double double1 = fDistribution0.density(690.13757277084);
      double double2 = fDistribution0.density_original(2.3414841777613345E-218);
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.probability((-4720.0), (-4720.0));
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.getNumericalMean();
      double double7 = fDistribution0.density(1.0480012038435937);
      double double8 = fDistribution0.cumulativeProbability(4.922695614571428);
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double9 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double10 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double11 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportConnected();
      double double12 = fDistribution0.getSolverAbsoluteAccuracy();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1820.748152983, 1820.748152983);
      double double0 = fDistribution0.cumulativeProbability((-1248.0));
      double double1 = fDistribution0.density(93.763002);
      double double2 = fDistribution0.cumulativeProbability(0.0);
      double double3 = fDistribution0.inverseCumulativeProbability(7.873970951802825E-104);
      double double4 = fDistribution0.inverseCumulativeProbability(0.0);
      double double5 = fDistribution0.density_original(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1192()  throws Throwable  {
    try {
      Well44497b well44497b0 = new Well44497b(0L);
      byte[] byteArray0 = new byte[5];
      byteArray0[0] = (byte) (-65);
      byteArray0[1] = (byte)44;
      byteArray0[2] = (byte)118;
      byteArray0[3] = (byte)0;
      byteArray0[4] = (byte) (-71);
      well44497b0.nextBytes(byteArray0);
      well44497b0.nextBytes(byteArray0);
      float float0 = well44497b0.nextFloat();
      well44497b0.nextBytes(byteArray0);
      FDistribution fDistribution0 = new FDistribution(well44497b0, 1057.845, 2867.223116857, 0.0);
      well44497b0.setSeed((int) (byte) (-65));
      double double0 = well44497b0.nextGaussian();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      Well44497b well44497b0 = new Well44497b(0L);
      byte[] byteArray0 = new byte[5];
      byteArray0[0] = (byte) (-65);
      byteArray0[1] = (byte)44;
      byteArray0[2] = (byte)118;
      byteArray0[3] = (byte)0;
      byteArray0[4] = (byte) (-71);
      well44497b0.nextBytes(byteArray0);
      float float0 = well44497b0.nextFloat();
      well44497b0.nextBytes(byteArray0);
      FDistribution fDistribution0 = new FDistribution(well44497b0, 1057.845, 2867.223116857, 0.0);
      well44497b0.setSeed((int) (byte) (-65));
      double double0 = well44497b0.nextGaussian();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2028()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2638.275391, 2638.275391);
      fDistribution0.reseedRandomGenerator(0L);
      double double0 = fDistribution0.cumulativeProbability(1.0E-9);
      double double1 = fDistribution0.getNumericalVariance();
      double double2 = fDistribution0.sample();
      double double3 = fDistribution0.density(2638.275391);
      double double4 = fDistribution0.density_original(2638.275391);
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.getNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double7 = fDistribution0.density(0.5);
      double double8 = fDistribution0.density_original((-1126.0948));
      boolean boolean1 = fDistribution0.isSupportLowerBoundInclusive();
      double double9 = fDistribution0.getSupportUpperBound();
      double double10 = fDistribution0.calculateNumericalVariance();
      FDistribution fDistribution1 = new FDistribution(2403.0, 0.0015201725078818182, 23847.063284051917);
      double double11 = fDistribution1.getSupportLowerBound();
      double double12 = fDistribution0.cumulativeProbability(0.0015201725078818182);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1220()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2638.275391, 3423.002155);
      fDistribution0.reseedRandomGenerator(0L);
      double double0 = fDistribution0.density((-1480.05945556236));
      double double1 = fDistribution0.cumulativeProbability((-1480.05945556236));
      double double2 = fDistribution0.getNumericalVariance();
      double double3 = fDistribution0.density(3423.002155);
      double double4 = fDistribution0.density_original(3423.002155);
      double double5 = fDistribution0.getSupportLowerBound();
      double double6 = fDistribution0.getNumericalVariance();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1809_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(0.5, 0.5);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.getSupportUpperBound();
      double double2 = fDistribution0.density(Double.POSITIVE_INFINITY);
      double double3 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double4 = fDistribution0.getSupportUpperBound();
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double5 = fDistribution0.sample();
      double double6 = fDistribution0.cumulativeProbability((-2796.85747134));
      double double7 = fDistribution0.probability(1.4954928881576769E-117, 0.6787578402650871);
      FDistribution fDistribution1 = new FDistribution(2314.4554, 1.0E-6);
      double double8 = fDistribution1.getNumericalVariance();
      Well1024a well1024a0 = new Well1024a();
      Well1024a well1024a1 = new Well1024a((int) (byte) (-43));
      byte[] byteArray0 = new byte[5];
      byteArray0[0] = (byte) (-46);
      byteArray0[1] = (byte) (-43);
      byteArray0[2] = (byte) (-43);
      byteArray0[3] = (byte) (-43);
      byteArray0[4] = (byte) (-46);
      well1024a1.nextBytes(byteArray0);
      double double9 = fDistribution0.cumulativeProbability((-841.8971655));
      double double10 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      Well1024a well1024a0 = new Well1024a();
      float float0 = well1024a0.nextFloat();
      float float1 = well1024a0.nextFloat();
      FDistribution fDistribution0 = new FDistribution(well1024a0, 4.0, 4.0, 2806.9);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double2 = fDistribution0.cumulativeProbability((-2344.44885));
      double double3 = fDistribution0.getSupportLowerBound();
      double double4 = fDistribution0.density(478.39);
      double double5 = fDistribution0.sample();
      double double6 = well1024a0.nextGaussian();
      double double7 = fDistribution0.probability((-1689.0), 0.0);
      byte[] byteArray0 = new byte[8];
      byteArray0[0] = (byte) (-41);
      byteArray0[1] = (byte) (-116);
      byteArray0[2] = (byte) (-60);
      byteArray0[3] = (byte) (-1);
      byteArray0[4] = (byte)0;
      byteArray0[5] = (byte)0;
      byteArray0[6] = (byte) (-46);
      byteArray0[7] = (byte)64;
      well1024a0.nextBytes(byteArray0);
      double double8 = fDistribution0.cumulativeProbability(1100.0);
      double double9 = fDistribution0.getSupportLowerBound();
      double double10 = fDistribution0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1331()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1856.9, 1884.0601556987);
      double double0 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator((-2006L));
      double double1 = fDistribution0.getNumericalVariance();
      ISAACRandom iSAACRandom0 = new ISAACRandom();
      double double2 = fDistribution0.sample();
      double double3 = fDistribution0.calculateNumericalVariance();
      FDistribution fDistribution1 = new FDistribution(iSAACRandom0, 0.00214656033652471, 0.9743764635546194, 2.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2043()  throws Throwable  {
    try {
      int[] intArray0 = new int[7];
      intArray0[1] = 1;
      intArray0[2] = 105;
      intArray0[3] = 1;
      intArray0[4] = 690;
      intArray0[5] = 890;
      intArray0[6] = 136;
      FDistribution fDistribution0 = new FDistribution(433.791743748674, 1);
      double double0 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator(690);
      double double1 = fDistribution0.getNumericalVariance();
      ISAACRandom iSAACRandom0 = new ISAACRandom();
      double double2 = fDistribution0.sample();
      double double3 = fDistribution0.calculateNumericalVariance();
      FDistribution fDistribution1 = new FDistribution(iSAACRandom0, 136, 1.0E-9, 4883.8708);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2030()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3691.0, 3691.0, (-479.7232249));
      double double0 = fDistribution0.density_original(3691.0);
      FDistribution fDistribution1 = new FDistribution(3691.0, 2.9606109239660686E8);
      double double1 = fDistribution1.sample();
      double double2 = fDistribution1.calculateNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1784()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0);
      double double0 = fDistribution0.cumulativeProbability(488.01757539351);
      double double1 = fDistribution0.density(1.1333115551119572);
      double double2 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double3 = fDistribution0.getSupportLowerBound();
      double double4 = fDistribution0.getSolverAbsoluteAccuracy();
      double double5 = fDistribution0.getSolverAbsoluteAccuracy();
      double double6 = fDistribution0.getNumericalMean();
      double double7 = fDistribution0.probability(2.510812179067931E-272, 0.5000000000000293);
      double double8 = fDistribution0.probability((-2160.4243672331118), 0.49999999999997063);
      double double9 = fDistribution0.density_original(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1513()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY);
      double double0 = fDistribution0.density_original(6.39485115791896E288);
      double double1 = fDistribution0.cumulativeProbability((-833.4128637495246));
      double double2 = fDistribution0.density(Double.POSITIVE_INFINITY);
      double double3 = fDistribution0.getDenominatorDegreesOfFreedom();
      double double4 = fDistribution0.getSupportLowerBound();
      double double5 = fDistribution0.getSolverAbsoluteAccuracy();
      double double6 = fDistribution0.getSolverAbsoluteAccuracy();
      double double7 = fDistribution0.getNumericalMean();
      double double8 = fDistribution0.probability((-1.0), 0.0);
      double double9 = fDistribution0.probability((-821.6452645424309), 1059.853559261694);
      double double10 = fDistribution0.density_original(0.0);
      double double11 = fDistribution0.density_original(Double.POSITIVE_INFINITY);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test856()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0);
      double double0 = fDistribution0.density((-2897.921486753547));
      double double1 = fDistribution0.density_original(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1579()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(935.8, 935.8);
      double double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test600()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(0.38374656438827515, 1.3469617366790771);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.sample();
      double double2 = fDistribution0.density(12.76690777181383);
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      FDistribution fDistribution1 = new FDistribution(1.677721600000582E16, 1222.61, 1222.61);
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.getSupportUpperBound();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0E-9, 1.0E-9, 1.0E-9);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test992()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0E-9, 1.0E-9);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test914()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0E-9, 1.0E-9, 0.0);
      double double0 = fDistribution0.inverseCumulativeProbability(1.0E-9);
      double double1 = fDistribution0.inverseCumulativeProbability(0.0);
      double double2 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1131_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4581.84108, 4581.84108);
      double double0 = fDistribution0.sample();
      double double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      boolean boolean0 = fDistribution0.isSupportConnected();
      double double2 = fDistribution0.getSupportUpperBound();
      double double3 = fDistribution0.cumulativeProbability(1.0E-9);
      double double4 = fDistribution0.density_original((-849.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1063()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3263.0471, 4845.257104389439);
      double double0 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0E-9, 1.0E-9, 0.0);
      double double0 = fDistribution0.inverseCumulativeProbability(0.0);
      double double1 = fDistribution0.getNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test973()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0E-9, 1.0E-9, 0.0);
      double double0 = fDistribution0.probability(0.0, 0.0);
      double double1 = fDistribution0.inverseCumulativeProbability(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2195()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1656.25, 1656.25, 1656.25);
      double double0 = fDistribution0.density_original(1656.25);
      double double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double2 = fDistribution0.density_original((-1614.49444298));
      double double3 = fDistribution0.density_original(1.956199868121249E282);
      double double4 = fDistribution0.getNumericalMean();
      double double5 = fDistribution0.calculateNumericalVariance();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1835()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1656.25, 1656.25);
      double double0 = fDistribution0.density((-695.33100553));
      double double1 = fDistribution0.cumulativeProbability(1656.25);
      double double2 = fDistribution0.density_original(1656.25);
      double double3 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator(1646L);
      double double4 = fDistribution0.getNumericalMean();
      double double5 = fDistribution0.calculateNumericalVariance();
      double double6 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double7 = fDistribution0.density_original((-695.33100553));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1728()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(530.86685, 530.86685, (-196.402));
      double double0 = fDistribution0.probability((-196.402), 1948.999851);
      double double1 = fDistribution0.density(530.86685);
      Well19937a well19937a0 = new Well19937a();
      byte[] byteArray0 = new byte[7];
      byteArray0[0] = (byte) (-125);
      byteArray0[3] = (byte) (-44);
      byteArray0[4] = (byte) (-1);
      byteArray0[5] = (byte) (-125);
      byteArray0[6] = (byte)0;
      well19937a0.nextBytes(byteArray0);
      double double2 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY;
      double double3 = fDistribution0.getNumericalMean();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double4 = well19937a0.nextGaussian();
      int int0 = well19937a0.nextInt(1);
      boolean boolean1 = fDistribution0.isSupportConnected();
      boolean boolean2 = fDistribution0.isSupportLowerBoundInclusive();
      FDistribution fDistribution1 = new FDistribution(1.0E-6, (byte)36);
      double double5 = fDistribution1.getSupportUpperBound();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density((byte)0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1656.25, 1656.25);
      double double0 = fDistribution0.cumulativeProbability(1656.25);
      double double1 = fDistribution0.density_original(1656.25);
      double double2 = fDistribution0.sample();
      fDistribution0.reseedRandomGenerator(1646L);
      double double3 = fDistribution0.getNumericalMean();
      double double4 = fDistribution0.calculateNumericalVariance();
      double double5 = fDistribution0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test934_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.0, 1.0, 1.0);
      double double0 = fDistribution0.getNumericalVariance();
      fDistribution0.reseedRandomGenerator(0L);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test284()  throws Throwable  {
    try {
      ISAACRandom iSAACRandom0 = new ISAACRandom();
      int[] intArray0 = new int[7];
      intArray0[0] = 0;
      intArray0[1] = 1495;
      intArray0[2] = (-1);
      intArray0[3] = 1495;
      intArray0[4] = (-1);
      intArray0[5] = (-1);
      intArray0[6] = 1004;
      Well44497a well44497a0 = new Well44497a(intArray0);
      float float0 = well44497a0.nextFloat();
      Well44497a well44497a1 = new Well44497a((long) 1495);
      well44497a1.setSeed(intArray0);
      FDistribution fDistribution0 = new FDistribution(iSAACRandom0, 2.6475448608398438, 2386.314181, 733.0);
      double double0 = fDistribution0.cumulativeProbability((double) (-1));
      double double1 = fDistribution0.cumulativeProbability((-2508.114));
      fDistribution0.reseedRandomGenerator((-4258L));
      double double2 = fDistribution0.density_original((-1582.81398125666));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(272.9, 272.9, 272.9);
      double double0 = fDistribution0.getNumeratorDegreesOfFreedom();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double1 = fDistribution0.getSolverAbsoluteAccuracy();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1876()  throws Throwable  {
    try {
      Well19937a well19937a0 = new Well19937a();
      FDistribution fDistribution0 = new FDistribution(3.203391672602453E-8, 1.573964437869041E134, (-1.1918070206953359E-228));
      double double0 = fDistribution0.cumulativeProbability((-514.1263));
      FDistribution fDistribution1 = new FDistribution(1.0157477855682373, 1.7329144477844238, 3.115616594184543E-9);
      boolean boolean0 = fDistribution1.isSupportConnected();
      double double1 = fDistribution1.density(Double.POSITIVE_INFINITY);
      double double2 = fDistribution1.density(1.141090057952);
      double double3 = fDistribution1.inverseCumulativeProbability(1.0E-9);
      double double4 = fDistribution1.sample();
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution1.density_original(1.0294301092654604E-8);
      fDistribution1.reseedRandomGenerator(642L);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test265()  throws Throwable  {
    try {
      Well19937a well19937a0 = new Well19937a();
      FDistribution fDistribution0 = new FDistribution(3.203391672602453E-8, 1.573964437869041E134, (-1.1918070206953359E-228));
      double double0 = fDistribution0.cumulativeProbability((-514.1263));
      FDistribution fDistribution1 = new FDistribution(1.0157477855682373, 1.7329144477844238, 3.115616594184543E-9);
      boolean boolean0 = fDistribution1.isSupportConnected();
      double double1 = fDistribution1.density(1.1410900579518277);
      double double2 = fDistribution1.inverseCumulativeProbability(1.0E-9);
      double double3 = fDistribution1.sample();
      double double4 = fDistribution0.getNumericalVariance();
      double double5 = fDistribution1.density_original(1.0294301092654604E-8);
      fDistribution1.reseedRandomGenerator(642L);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test985_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1097.4755578401, 1539.212222738748);
      double double0 = fDistribution0.getSupportLowerBound();
      fDistribution0.reseedRandomGenerator(0L);
      double double1 = fDistribution0.cumulativeProbability(1.0E-9);
      double double2 = fDistribution0.probability(1097.4755578401, 1539.212222738748);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test420()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4.817319356453926E214, 4.817319356453926E214, 4.817319356453926E214);
      double double0 = fDistribution0.density_original(4.817319356453926E214);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1383()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3994.265, 3994.265);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.density_original(3994.265);
      double double2 = fDistribution0.inverseCumulativeProbability(0.0);
      double double3 = fDistribution0.density(1.0E-9);
      double double4 = fDistribution0.getNumericalVariance();
      double double5 = fDistribution0.getSolverAbsoluteAccuracy();
      Well44497a well44497a0 = new Well44497a(1136884512);
      FDistribution fDistribution1 = new FDistribution(well44497a0, 3.9335373658569176E-259, 3137.86684799976, (-71.0));
      double double6 = fDistribution1.density_original((-71.0));
      double double7 = fDistribution1.calculateNumericalVariance();
      double double8 = fDistribution1.getSupportLowerBound();
      double double9 = fDistribution1.getNumericalMean();
      double double10 = fDistribution1.density((-71.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1736_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3994.265, 3994.265);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.density_original(3994.265);
      double double2 = fDistribution0.probability((-2436.0), (-2113.6752281176896));
      double double3 = fDistribution0.sample();
      double double4 = fDistribution0.density_original(1.0418918370334358);
      fDistribution0.reseedRandomGenerator(0L);
      double double5 = fDistribution0.density(7.592994169448272E-14);
      double double6 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY;
      double double7 = fDistribution0.density(7.592994169448272E-14);
      double double8 = fDistribution0.getSupportLowerBound();
      double double9 = fDistribution0.getSupportUpperBound();
      double double10 = fDistribution0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test997()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(3994.265, 3994.265);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.density_original(3994.265);
      double double2 = fDistribution0.inverseCumulativeProbability(0.0);
      double double3 = fDistribution0.density(1.0E-9);
      double double4 = fDistribution0.cumulativeProbability(0.0010031930998139914);
      double double5 = fDistribution0.density(3137.86684799976);
      double double6 = fDistribution0.getSupportLowerBound();
      double double7 = fDistribution0.getSupportUpperBound();
      double double8 = fDistribution0.getNumeratorDegreesOfFreedom();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2114()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4065.797, 402.5161791488298);
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double0 = fDistribution0.density_original(1.0E-6);
      double double1 = fDistribution0.cumulativeProbability(402.5161791488298);
      double double2 = fDistribution0.getSolverAbsoluteAccuracy();
      double double3 = fDistribution0.getSupportLowerBound();
      double double4 = fDistribution0.density(1.0);
      boolean boolean1 = fDistribution0.isSupportUpperBoundInclusive();
      double double5 = fDistribution0.cumulativeProbability(0.0);
      double double6 = fDistribution0.getNumeratorDegreesOfFreedom();
      boolean boolean2 = fDistribution0.isSupportUpperBoundInclusive();
      double double7 = fDistribution0.getSupportLowerBound();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1383_dup1()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(4065.797, 826.50042129, 402.5161791488298);
      boolean boolean0 = fDistribution0.isSupportUpperBoundInclusive();
      double double0 = fDistribution0.calculateNumericalVariance();
      double double1 = fDistribution0.density(32.0);
      double double2 = fDistribution0.cumulativeProbability(0.15915494309189535);
      double double3 = fDistribution0.getSolverAbsoluteAccuracy();
      FDistribution fDistribution1 = new FDistribution(826.50042129, 0.09653235263005393, 4065.797);
      double double4 = fDistribution1.getSupportLowerBound();
      double double5 = fDistribution0.getNumericalVariance();
      boolean boolean1 = fDistribution0.isSupportUpperBoundInclusive();
      double double6 = fDistribution1.density_original(0.0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1205()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(5.724180836308973E-124, 1230.839879);
      double double0 = fDistribution0.density(5.724180836308973E-124);
      double double1 = fDistribution0.density(5.724180836308973E-124);
      double double2 = fDistribution0.density(1230.839879);
      double double3 = fDistribution0.getNumeratorDegreesOfFreedom();
      double double4 = fDistribution0.inverseCumulativeProbability(1.9426261544163577E-8);
      double double5 = fDistribution0.getNumericalVariance();
      double double6 = fDistribution0.density(1230.839879);
      double double7 = fDistribution0.density_original((-831.4877));
      double double8 = fDistribution0.density_original((-404.74872422));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1090()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(696.0, 901.42560599091);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1.0965577516112497);
      double double2 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test887()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(739.686512948525, 930.1240432011579);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1.094223483157714);
      double double2 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test761()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(739.686512948525, 901.42560599091);
      double double0 = fDistribution0.sample();
      double double1 = fDistribution0.density_original(1.0949652174359916);
      double double2 = fDistribution0.sample();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test964()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1806.486, 1806.486, 0.0);
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double0 = fDistribution0.getNumericalMean();
      Well44497b well44497b0 = new Well44497b((int[]) null);
      FDistribution fDistribution1 = new FDistribution(well44497b0, 1806.486, 1806.486, 3000.96844030522);
      double double1 = fDistribution1.density_original(1.0E-6);
      boolean boolean1 = fDistribution1.isSupportConnected();
      boolean boolean2 = fDistribution0.isSupportUpperBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution1.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup2()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(1.695838923802857E-243, 1.695838923802857E-243, 1.695838923802857E-243);
      double double0 = fDistribution0.getNumericalVariance();
      double double1 = fDistribution0.probability(2.0, Double.NaN);
      double double2 = fDistribution0.probability((-757.7), 1.695838923802857E-243);
      double double3 = fDistribution0.inverseCumulativeProbability(0.0);
      double double4 = fDistribution0.getSupportUpperBound();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double5 = fDistribution0.getNumericalMean();
      boolean boolean1 = fDistribution0.isSupportConnected();
      boolean boolean2 = fDistribution0.isSupportUpperBoundInclusive();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test346()  throws Throwable  {
    try {
      FDistribution fDistribution0 = new FDistribution(450.5103428066537, 450.5103428066537, 592.8753);
      fDistribution0.reseedRandomGenerator((-1104L));
      double double0 = fDistribution0.probability(2.043049589651736E-8, 450.5103428066537);
      double double1 = fDistribution0.density_original((-675.61030676149));
      double double2 = fDistribution0.sample();
      boolean boolean0 = fDistribution0.isSupportLowerBoundInclusive();
      double double3 = fDistribution0.getNumericalVariance();
      double double4 = fDistribution0.cumulativeProbability(3852.2861216154);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      fDistribution0.density(0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}