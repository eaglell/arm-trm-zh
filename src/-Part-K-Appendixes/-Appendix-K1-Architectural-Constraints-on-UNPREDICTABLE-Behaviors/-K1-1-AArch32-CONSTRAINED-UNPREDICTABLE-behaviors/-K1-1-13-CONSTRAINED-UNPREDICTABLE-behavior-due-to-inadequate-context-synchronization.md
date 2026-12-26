##### ​K1.1.13 CONSTRAINED
UNPREDICTABLE behavior due to inadequate context
synchronization

##### K1.1.13 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior due to inadequate context synchronization

The Arm architecture requires that changes to System registers must be synchronized before they take effect. This can lead to <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior if the synchronization has not been performed.

In these cases, the behavior of the PE is consistent with the unsynchronized control value being either the old value or the new value.

Where multiple control values are updated but not yet synchronized, each control value might independently be the old value or the new value.

In addition, where the unsynchronized control value applies to different areas of functionality, or what an implementation has constructed as different areas of functionality, those areas might independently treat the control value as being either the old value or the new value.

The choice between these behaviors might, in some implementations, vary for each use of a control value.
