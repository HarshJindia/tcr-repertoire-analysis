clone_category <- function(n) {
  as.character(cut(n, breaks = c(0, 1, 5, 20, 100, Inf),
    labels = c("Single (1)", "Small (2-5)", "Medium (6-20)", "Large (21-100)", "Hyperexpanded (>100)")))
}
repertoire_metrics <- function(x) {
  if (!length(x)) return(c(Richness = NA_real_, Shannon = NA_real_, Simpson = NA_real_, Dominant_fraction = NA_real_))
  p <- as.numeric(table(x)) / length(x)
  c(Richness = length(p), Shannon = -sum(p * log(p)), Simpson = 1 - sum(p^2), Dominant_fraction = max(p))
}
