##### ​A1.7.2
Faults, errors, and failures

##### A1.7.2 故障、错误与失效

<div class="documents-inline-definition-list">

R <sub>NVNNC</sub>  
<div id="nvnnc">

当服务实现了系统功能时，即交付了<span id="mdterm_correct_service">正确服务</span>（correct service）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QWSVK</sub>  
<div id="qwsvk">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service">正确服务</a>可能包括：

- 产生正确的结果。

- 在分配给任务的时间内产生结果。

- 不泄露机密或安全信息。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KRTSC</sub>  
<div id="krtsc">

为了描述 RAS 扩展（RAS Extension）和 RAS 系统架构（RAS System Architecture），对偏离<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service">正确服务</a>的情况使用以下术语进行定义：

- <span id="mdterm_ras_failure">失效</span>（failure）是偏离正确服务的事件。这包括数据损坏、数据丢失和服务丢失。

- <span id="mdterm_ras_error">错误</span>（error）是对正确服务的偏离。一个具有<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error">错误</a>的不正确值称为<span id="mdterm_ras_corrupt">已损坏的</span>（corrupt）。

- <span id="mdterm_ras_fault">故障</span>（fault）是错误的原因。

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNBDX</sub>  
<div id="jnbdx">

存在但未被检测到的错误称为<span id="mdterm_ras_latent_error">潜伏错误</span>（latent error）或<span id="mdterm_ras_undetected_error">未检测错误</span>（undetected error）。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TNQPK</sub>  
<div id="tnqpk">

在没有错误检测机制的系统中，所有错误都是<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error">潜伏错误</a>，并由各组件<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">静默传播</a>（silently propagated），直到它们被掩蔽或导致<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure">失效</a>。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GRYKV</sub>  
<div id="grykv">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure">失效</a>的严重程度可以从轻微到灾难性：

- <span id="mdterm_ras_minor_failure">轻微失效</span>（minor failure）的有害后果与交付正确服务所提供的收益具有相近的代价。

- <span id="mdterm_ras_catastrophic_failure">灾难性失效</span>（catastrophic failure）的有害后果比交付正确服务所提供的收益高出若干数量级，甚至高到无法比较。

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NMGPQ</sub>  
<div id="nmgpq">

系统中的故障有许多来源，包括软件故障和硬件故障：

- *硬件故障*（hardware fault）源于硬件或影响硬件。

- *软件故障*（software fault）影响软件，即程序或数据。

RAS 扩展和 RAS 系统架构主要针对由硬件故障产生的错误。这些错误分为两大类：

- 瞬态故障（transient fault）。

- 非瞬态故障或*持久故障*（persistent fault）。

</div>

</div>