##### ​A1.7.3
General taxonomy of errors

##### A1.7.3 错误的一般分类

###### A1.7.3.1 错误检测

<div class="documents-inline-definition-list">

R <sub>FHXWP</sub>  
<div id="fhxwp">

当组件访问内存或其他状态时，可能会在该内存或状态中检测到<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error">错误</a>。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WKPVR</sub>  
<div id="wkpvr">

该错误可能会被组件<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">纠正</a>（corrected）或<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">延迟</a>（deferred），或者作为<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">延迟错误</a>（Deferred error）或<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error">已检测错误</a>（Detected error）向另一组件<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal">发出信号</a>（signaled）。

</div>

</div>

###### A1.7.3.2 错误传播

<div class="documents-inline-definition-list">

R <sub>LRZDN</sub>  
<div id="lrzdn">

当事务（transaction）的生产者将该事务的一个值或其他信号传递给该事务的消费者时，即发生一次<span id="mdterm_ras_transaction">事务</span>。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VYCCX</sub>  
<div id="vyccx">

事务是生产者为消费者所提供服务的一部分。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RHGDL</sub>  
<div id="rhgdl">

在许多协议和服务接口定义中，一个高层级事务由一系列操作组成，例如在*请求者*（Requester）与*完成者*（Completer）之间。

在本手册中，*生产者*（producer）与*消费者*（consumer）之间最基本的单向传输形式被视为一次<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction">事务</a>。

也就是说，该操作序列中的每一个操作都被视为一次独立的<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction">事务</a>。对于某些操作（例如请求），请求者是生产者，完成者是消费者。对于其他操作（例如响应），完成者是生产者，请求者是消费者。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SKZZG</sub>  
<div id="skzzg">

当服务接口因错误而不正确时，该错误由<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction">事务</a>的生产者<span id="mdterm_ras_propagate">传播</span>（propagated）。该错误被传播给消费者。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CHCCV</sub>  
<div id="chccv">

错误由对<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service">正确服务</a>的偏离所<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_propagate">传播</a>，包括发生以下任一情况时（若该故障未被激活，则这些情况本不会发生）：

- 一个<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt">已损坏的</a>值从生产者传递到消费者。

- 发生了本不应发生的事务或其他操作。

- 本应发生的事务或其他操作没有发生。

- 观察到单处理器语义的丢失，或多处理器一致性系统中任何其他一致性的丢失。

- 更改事务或其他操作的时序和/或顺序，使得这些事务或操作的时序和/或顺序不正确。在这种情况下，服务接口定义了事务和其他操作可接受的时序和/或顺序。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YFBRV</sub>  
<div id="yfbrv">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_transaction">事务</a>的服务接口可能包括以下手段，用以<span id="mdterm_ras_signal">发出信号</span>表明该事务正在传播以下内容之一：

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error">已检测错误</a>。

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">延迟错误</a>。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BHWVX</sub>  
<div id="bhwvx">

如果事务的消费者无法检测到该错误，并因该事务而消耗了一个<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_undetected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_undetected_error">未检测错误</a>，则该错误被事务的生产者<span id="mdterm_ras_silently_propagate">静默传播</span>。这可能是由以下原因之一造成的：

- 该错误存在于事务上，但未被生产者检测到。该错误被生产者<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>。

- 该错误存在于事务上，但未作为错误<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal">发出信号</a>给消费者。例如，一个<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt">已损坏的</a>值在事务中传递，而没有表明其已损坏。该错误被生产者<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FPBYS</sub>  
<div id="fpbys">

如果原本正确的事务导致一个潜伏的、可能可检测的错误变得无法检测，则该错误被该事务的消费者<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>。

> <span class="documents-figcap"> 示例 A1-2 </span>
>
> <div>
>
> </div>
>
> 对<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_protection_granule">保护粒度</a>（protection granule）的部分写入移除了<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">毒化标记</a>（poison），使该位置中未更改的部分保持<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_corrupt">已损坏的</a>状态。为实现部分写入，消费者在逻辑上读取该位置的当前值，修改该值，然后将修改后的值写回。这些是消费者内部静默传播该错误的内部事务。在此示例中，生产者和事务上均不存在错误。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QXRLB</sub>  
<div id="qxrlb">

错误可能会被系统中的组件<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_propagate">传播</a>，直到发生以下情况之一：

- 错误被掩蔽，不影响系统的结果。

  该错误可能被掩蔽的原因是：已损坏的值被丢弃或被覆盖，或者该错误被检测并移除。

- 错误影响系统的服务接口，并可能导致失效。如果该错误已被<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>到服务接口，则：

  - 这属于静默数据损坏（Silent Data Corruption），即 <span id="mdterm_sdc">SDC</span>。

  - 此类失效的比率（以每十亿器件工作小时的失效次数来度量）称为静默数据损坏失效率（Silent Data Corruption Failure-in-Time rate），即 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_sdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_sdc">SDC</a> <span id="mdterm_fit">FIT</span> 率。

  或者，该错误可能已被检测到，从而使系统调用错误处理和恢复。有关更多信息，另见*Arm<sup>®</sup> Reliability, Availability, and Serviceability (RAS) System Architecture, for A-profile architecture*（ARM IHI 0100）。

</div>

</div>

###### A1.7.3.3 感染与毒化

<div class="documents-inline-definition-list">

R <sub>KNHWB</sub>  
<div id="knhwb">

当组件消耗了一个更新该状态的<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error">未纠正错误</a>（Uncorrected error）时，该组件的状态变为<span id="mdterm_ras_infected">被感染</span>（infected）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TZBSW</sub>  
<div id="tzbsw">

如果一个值在组件的状态中被标记为处于错误状态，使得后续对该状态的访问将检测到该值带有此标记，并将其视为<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_error">已检测错误</a>，则该值在组件状态中被<span id="mdterm_ras_poisoned">毒化</span>（poisoned）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YBMFK</sub>  
<div id="ybmfk">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_poisoned">毒化标记</a>（poison）用于<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">延迟</a>（defer）一个错误。

</div>

</div>

###### A1.7.3.4 可遏制与不可遏制

<div class="documents-inline-definition-list">

R <sub>DXQRD</sub>  
<div id="dxqrd">

未检测错误在其未能检测到该错误的组件处是<span id="mdterm_ras_uncontained">未受遏制的</span>（uncontained）。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RJYRQ</sub>  
<div id="rjyrq">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">被静默传播的</a>错误在其<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>该错误的组件处是<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontained" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontained">未受遏制的</a>。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GJQNR</sub>  
<div id="gjqnr">

如果<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error">已检测未纠正错误</a>（Detected Uncorrected error）可能在该组件处<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontained" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontained">未受遏制</a>，则该错误<span id="mdterm_ras_uncontainable_at_component">在该组件处不可遏制</span>（uncontainable at the component）。如果<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error">已检测未纠正错误</a>并非<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component">在该组件处不可遏制</a>，则该错误<span id="mdterm_ras_containable_at_component">在该组件处可遏制</span>（containable at the component）。如果组件无法确定<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error">已检测未纠正错误</a>是<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component">在该组件处不可遏制</a>还是<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_containable_at_component" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_containable_at_component">在该组件处可遏制</a>，则该组件将该<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_detected_uncorrected_error">已检测未纠正错误</a>视为<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component">在该组件处不可遏制</a>。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MRDMR</sub>  
<div id="mrdmr">

一个<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_uncontainable_at_component">在该组件处不可遏制</a>的错误在系统层级可能是可遏制的。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWZGB</sub>  
<div id="nwzgb">

将错误报告为可遏制允许软件遏制该错误。这并不意味着硬件已经遏制了该错误。

</div>

</div>