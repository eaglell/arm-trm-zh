##### ​G5.2.2 VMSAv8-32 behavior when stage 2
address translation is disabled

##### G5.2.2 VMSAv8-32 behavior when stage 2 address translation is disabled

When stage 2 address translation is disabled:

- The IPA output from the stage 1 translation maps flat to the PA.

- The memory attributes and permissions from the stage 1 translation apply to the PA.

If the stage 1 address translation and the stage 2 address translation are both disabled, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-2-The-effects-of-disabling-address-translation-stages-on-VMSAv8-32-behavior/-G5-2-3-Behavior-of-instruction-fetches-when-all-associated-address-translations-are-disabled?lang=en#chdiehij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-2-The-effects-of-disabling-address-translation-stages-on-VMSAv8-32-behavior/-G5-2-3-Behavior-of-instruction-fetches-when-all-associated-address-translations-are-disabled?lang=en#chdiehij">Behavior of instruction fetches when all associated address translations are disabled</a>.
