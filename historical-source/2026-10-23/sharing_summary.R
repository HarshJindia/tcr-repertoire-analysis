sharing_metrics <- function(x, target) {
  if (!length(x) || !length(target)) return(c(Unique_shared_fraction = NA_real_, Cell_shared_fraction = NA_real_))
  c(Unique_shared_fraction = mean(unique(x) %in% unique(target)), Cell_shared_fraction = mean(x %in% unique(target)))
}
