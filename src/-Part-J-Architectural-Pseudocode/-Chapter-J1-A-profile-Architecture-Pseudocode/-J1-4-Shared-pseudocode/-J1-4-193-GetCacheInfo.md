##### ​J1.4.193 GetCacheInfo

##### J1.4.193 GetCacheInfo

<div>

    // GetCacheInfo()
    // ==============
    // Returns numsets, associativity & linesize in terms of actual bytes.
    impdef func GetCacheInfo(level : integer, cachetype : CacheType) => (integer, integer, integer)
    begin
        let numsets : integer = ImpDefInt(“Numsets for DC SW instructions”);
        let associativity : integer = ImpDefInt(“Associativity for DC SW instructions”);
        let linesize : integer = ImpDefInt(“Linesize for DC SW instructions”);
        return (numsets, associativity, linesize);
    end;

</div>
