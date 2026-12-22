lib <- Sys.getenv('BASIL06_R')
if (nzchar(lib)) .libPaths(c(lib, .libPaths()))
stopifnot(as.character(packageVersion('BiRewire')) == '3.38.0')
args <- commandArgs(trailingOnly=TRUE)
for (line in args[-1]) {
    a <- strsplit(line, '/', fixed=TRUE)[[1]]
    x <- do.call(rbind, lapply(a, function(s) as.integer(strsplit(s, '')[[1]])))
    for (seed in seq_len(as.integer(args[1]))-1L) {
        set.seed(seed)
        b <- BiRewire::birewire.rewire.bipartite(x, max.iter=10L*sum(x),
              verbose=FALSE, exact=FALSE)
        stopifnot(identical(dim(b),dim(x)), all(is.finite(b)), all(b %in% c(0,1)))
        cat(paste(as.vector(t(b)),collapse=''), '\n', sep='')
    }
}
