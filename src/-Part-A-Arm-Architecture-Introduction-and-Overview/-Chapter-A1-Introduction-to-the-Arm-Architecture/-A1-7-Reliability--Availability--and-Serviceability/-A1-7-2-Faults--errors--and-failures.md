##### ​A1.7.2
Faults, errors, and failures

##### A1.7.2 Faults, errors, and failures

<div class="documents-inline-definition-list">

R <sub>NVNNC</sub>  
<div id="nvnnc">

<span id="mdterm_correct_service">Correct service</span> is delivered when the service implements the system function.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QWSVK</sub>  
<div id="qwsvk">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service">Correct service</a> might include:

- Producing correct results.

- Producing results within the time allotted to the task.

- Not divulging secret or secure information.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KRTSC</sub>  
<div id="krtsc">

For the purpose of describing the RAS Extension and RAS System Architecture, deviation from <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_correct_service">correct service</a> is defined using the following terms:

- A <span id="mdterm_ras_failure">failure</span> is the event of deviation from correct service. This includes data corruption, data loss, and service loss.

- An <span id="mdterm_ras_error">error</span> is the deviation from correct service. An incorrect value that has an <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_error">error</a> is <span id="mdterm_ras_corrupt">corrupt</span>.

- A <span id="mdterm_ras_fault">fault</span> is the cause of the error.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNBDX</sub>  
<div id="jnbdx">

Errors that are present but not detected are <span id="mdterm_ras_latent_error">latent errors</span> or <span id="mdterm_ras_undetected_error">undetected errors</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TNQPK</sub>  
<div id="tnqpk">

In a system with no error detection, all errors are <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error">latent errors</a> and are <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_silently_propagate">silently propagated</a> by components until they are either masked or cause <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure">failure</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GRYKV</sub>  
<div id="grykv">

The severity of a <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_failure">failure</a> can range from minor to catastrophic:

- The harmful consequences of a <span id="mdterm_ras_minor_failure">minor failure</span> are of a similar cost to the benefits provided by correct service delivery.

- The harmful consequences of a <span id="mdterm_ras_catastrophic_failure">catastrophic failure</span> are orders of magnitude, or even incommensurably, higher than the benefit provided by correct service delivery.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NMGPQ</sub>  
<div id="nmgpq">

There are many sources of faults in a system, including both software and hardware faults:

- *Hardware faults* originate in, or affect, hardware.

- *Software faults* affect software, that is programs or data.

The RAS Extension and RAS System Architecture primarily address errors produced from hardware faults. These fall into two main areas:

- Transient faults.

- Non-transient or *persistent faults*.

</div>

</div>
