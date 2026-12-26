##### ​J1.4.459 Hint_RangePrefetch

##### J1.4.459 Hint_RangePrefetch

<div>

    // Hint_RangePrefetch()
    // ====================
    // Signals the memory system that data memory accesses from a specified range
    // of addresses are likely to occur in the near future. The memory system can
    // respond by taking actions that are expected to speed up the memory accesses
    // when they do occur, such as preloading the locations within the specified
    // address ranges into one or more caches.
    impdef func Hint_RangePrefetch(address : bits(64), length : integer, stride : integer,
                                   count : integer, reuse : integer, operation : bits(6))
    begin
        return;
    end;

</div>
