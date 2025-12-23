function searchLectures(query) {
  if (!query) {
    return [];
  }

  return [
    {
      title: "Test mühazirə",
      description: "Bu sadəcə test üçündür"
    }
  ];
}

module.exports = searchLectures;
