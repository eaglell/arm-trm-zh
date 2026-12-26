##### ​B2.2.3 Multi-copy atomicity

##### B2.2.3 Multi-copy atomicity

In a multiprocessing system, writes to a memory location are *multi-copy atomic* if the following conditions are both true:

- All writes to the same location are *serialized*, meaning they are observed in the same order by all observers, although some observers might not observe all of the writes.

- A read of a location does not return the value of a write until all observers observe that write.

> #### Note
>
> Writes that are not coherent are not multi-copy atomic.
