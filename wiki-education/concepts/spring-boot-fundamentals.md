---
type: concept
title: "Spring Boot Fundamentals"
domain: software-engineering
address: c-000264
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: high
sources:
  - "[[spring-boot-4-releases]]"
  - "[[java-platform-releases-2025-2026]]"
tags: [concept, spring-boot, spring, java, dependency-injection, jpa, rest-api]
related:
  - "[[modern-java-platform]]"
  - "[[java-virtual-threads]]"
  - "[[dip-hilt-dependency-injection]]"
  - "[[software-architecture-patterns]]"
  - "[[n-plus-one-query-problem]]"
  - "[[react-spring-boot-express-worked-example]]"
  - "[[DBS Interview Preparation]]"
---

# Spring Boot Fundamentals

**Spring Framework** is a Java framework built around dependency injection. **Spring Boot** adds automatic configuration, curated dependencies and an embedded server, so that an application runs with `java -jar`. The current version is **4.2.0**, released on 19 November 2026 (Source: [[spring-boot-4-releases]]).

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Core Ideas

| Idea | Meaning |
|---|---|
| **Inversion of control** | The container creates objects and connects them; your classes do not call `new` on their dependencies |
| **Bean** | An object managed by the container; one shared instance by default |
| **Starter** | A dependency that brings a tested set of libraries |
| **Auto-configuration** | Beans created because of what is on the classpath, unless you define your own |
| **Actuator** | Ready-made health and metrics endpoints |

`@SpringBootApplication` combines three annotations: `@Configuration`, `@EnableAutoConfiguration` and `@ComponentScan`.

Spring implements the same principle as Hilt on Android. See [[dip-hilt-dependency-injection]].

**Use constructor injection.** Spring recommends it, and a single constructor needs no `@Autowired` (Source: [[spring-boot-4-releases]]). Fields can be `final`, and a unit test can call the constructor without Spring.

Because beans are shared between requests, **do not keep request data in their fields**.

## Layers

`Controller` (HTTP) → `Service` (business rules and transactions) → `Repository` (database)

- Return a record as a data transfer object, not the JPA entity. This keeps the database design and private fields out of the API.
- Validate input with `@Valid` and annotations such as `@NotBlank`.
- Handle errors in one `@RestControllerAdvice` class.

See [[software-architecture-patterns]] for layered design.

## Example: a Task API

This is the Spring back end for the client in [[react-spring-boot-express-worked-example]]. **It has not been compiled**, because the Maven repository could not be reached.

Starters: `spring-boot-starter-webmvc`, `spring-boot-starter-data-jpa`, `spring-boot-starter-validation` and a database driver. Each public type goes in its own file.

```java
@Entity
class Task {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String title;
    private boolean done;

    protected Task() {}                       // required by JPA
    Task(String title) { this.title = title; }

    Long getId() { return id; }
    String getTitle() { return title; }
    boolean isDone() { return done; }
}

interface TaskRepository extends JpaRepository<Task, Long> {}

record CreateTask(@NotBlank String title) {}

record TaskResponse(Long id, String title, boolean done) {
    static TaskResponse from(Task t) {
        return new TaskResponse(t.getId(), t.getTitle(), t.isDone());
    }
}

@Service
class TaskService {
    private final TaskRepository tasks;
    TaskService(TaskRepository tasks) { this.tasks = tasks; }   // no @Autowired needed

    @Transactional(readOnly = true)
    public List<TaskResponse> list() {
        return tasks.findAll().stream().map(TaskResponse::from).toList();
    }

    @Transactional
    public TaskResponse create(CreateTask request) {
        return TaskResponse.from(tasks.save(new Task(request.title().trim())));
    }
}

@RestController
@RequestMapping("/api/tasks")
class TaskController {
    private final TaskService service;
    TaskController(TaskService service) { this.service = service; }

    @GetMapping
    List<TaskResponse> list() { return service.list(); }

    @PostMapping
    ResponseEntity<TaskResponse> create(@Valid @RequestBody CreateTask request) {
        TaskResponse task = service.create(request);
        return ResponseEntity.created(URI.create("/api/tasks/" + task.id())).body(task);
    }
}
```

## Four Common Traps

1. **`@Transactional` on a self-call does nothing.** Spring wraps the bean in a proxy, and a call from one method to another in the same class bypasses it. Move the method to another bean (Source: [[spring-boot-4-releases]]).
2. **Checked exceptions do not roll back** by default; only unchecked exceptions and errors do. Use `rollbackFor` to change this.
3. **N+1 queries.** Reading a lazy relation inside a loop sends one query for each row. Use a fetch join or an entity graph. See [[n-plus-one-query-problem]].
4. **Open Session in View is on by default**, so lazy loading works in the web layer and hides such queries. Consider `spring.jpa.open-in-view=false`.

## Configuration

- Keep settings in `application.yml`, with separate profiles such as `dev` and `prod`.
- Environment variables override the file: `SPRING_DATASOURCE_URL` sets `spring.datasource.url`.
- Group related settings in a `@ConfigurationProperties` record.
- Never commit secrets.

## Testing

| Test | Loads | Speed |
|---|---|---|
| Plain JUnit and Mockito | Nothing from Spring | Fastest |
| `@WebMvcTest` | The web layer only | Fast |
| `@DataJpaTest` | The JPA layer only | Medium |
| `@SpringBootTest` | The whole application | Slowest |

Use Testcontainers to test against the real database engine. Write most tests at the top of this table.

## What Changed in Version 4

| Change | Effect on older code and tutorials |
|---|---|
| Java 17 minimum, Jakarta EE 11 | `javax.annotation` and `javax.inject` annotations no longer work; use `jakarta` |
| Jackson 3 | Imports move to `tools.jackson`; dates become ISO-8601 text |
| Smaller modules | `spring-boot-starter-webmvc` is the web starter |
| API versioning built in | `@GetMapping(version = "1.1")` |
| Retry and concurrency limits built in | `@Retryable` and `@ConcurrencyLimit` |
| `RestTemplate` deprecated | Use `RestClient`, and `RestTestClient` in tests |
| Undertow removed | Use Tomcat or Jetty |

(Source: [[spring-boot-4-releases]]). Free support for 3.5 ended in June 2026, so new projects should start on 4.2.

## Security

Adding Spring Security protects every endpoint by default. Define a `SecurityFilterChain` bean to open the public ones. Expose only the Actuator endpoints that are needed, because `env` and `heapdump` can leak secrets. Keep CSRF protection on when the browser authenticates with cookies.
