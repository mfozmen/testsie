# Java and Kotlin

| Need | Use |
|---|---|
| Runner | JUnit 5 with AssertJ if present; Kotest if the repo uses it |
| Coverage | JaCoCo: `mvn test jacoco:report`, `gradle test jacocoTestReport` |
| Mutation | PIT; `pitest-junit5-plugin` for JUnit 5; the `info.solidsoft.pitest` plugin on Gradle |
| Architecture | ArchUnit; Konsist for Kotlin |
| Integration | Testcontainers; Spring `@DataJpaTest`, `@WebMvcTest` |
| E2E | Playwright for Java, REST Assured |
| Property | jqwik; Kotest property testing |
| Contract | Pact JVM, Spring Cloud Contract |

## Mutation (Maven)

```xml
<plugin>
  <groupId>org.pitest</groupId>
  <artifactId>pitest-maven</artifactId>
  <version><!-- latest --></version>
  <dependencies>
    <dependency> <!-- JUnit 5 only; without it PIT cannot run the tests -->
      <groupId>org.pitest</groupId>
      <artifactId>pitest-junit5-plugin</artifactId>
      <version><!-- latest --></version>
    </dependency>
  </dependencies>
  <configuration>
    <targetClasses><param>shop.cart.*</param></targetClasses>
    <outputFormats><param>XML</param></outputFormats>
    <fullMutationMatrix>true</fullMutationMatrix>
    <timestampedReports>false</timestampedReports>
  </configuration>
</plugin>
```

`mvn test-compile org.pitest:pitest-maven:mutationCoverage`, report in
`target/pit-reports/mutations.xml`.

- `fullMutationMatrix` lists every killing test, only with XML. PIT calls it
  partially supported; if it misbehaves, drop it and treat the list as partial.
- By default PIT mutates everything. Always set `targetClasses`.

## Traps

- JaCoCo counts code nobody can reach as missed. Report it, do not chase it.
- `assertThat(x)` with nothing after it checks nothing.
- `assertThrows` around a block with several calls: keep only the throwing one.
- `verify(mock)` on every collaborator is a change detector.
- `@SpringBootTest` for plain logic is the wrong level; build the object.
- H2 in place of the production database hides dialect bugs.
- Kotlin adds synthetic branches (null checks, `when`, data classes) that need no test.
