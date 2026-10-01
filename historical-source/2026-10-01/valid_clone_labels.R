valid_clones <- function(x) {
  x <- as.character(x)
  unique(x[
    !is.na(x) &
    x != "" &
    x != "NA"
  ])
}
